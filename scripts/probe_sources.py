#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""影视壳（TVBox 类）源接口跟踪与验活。

设计要点（相对仓库原有 build_config.py 的改动）：
1. 由本机（DSH 定时任务）调度，每天 4 次（北京 07:00 / 12:00 / 18:00 / 23:00），
   不走 GitHub Actions，产物推送到 fenghao0/vbox-jk。
2. 先去重再验活：同一 API 只测一次；同一域名串行、不同域名并行，
   避免把同一个源站打爆被限速。
3. 验活口径与 build_config.py 保持一致：请求 `?ac=list`，
   能解析出 CMS JSON（含 list/class）或 XML（含 list 节点）才算通过。
4. 新增两样产物：
   - status.json：机器可读跟踪快照，含历史健康度、连续失败次数、成功次数。
   - LINKS.md：在原内容基础上追加“本轮可用源清单”和“状态变化”。
5. 复用上一轮成功的验活结果做兜底：某源本轮只是临时超时，
   不会立刻从 tvbox-ok.json 里消失（可用 OK_GRACE 控制）。

只在 GitHub Actions 里运行，仅用 Python 标准库，无第三方依赖。
"""
from __future__ import annotations

import concurrent.futures as cf
import http.client
import json
import os
import random
import re
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime, timedelta, timezone

SRC = "cmstv.json"
UPSTREAM_DIR = "upstream"
OUT_DIR = "config"
ALL_OUT = os.path.join(OUT_DIR, "tvbox-all.json")
OK_OUT = os.path.join(OUT_DIR, "tvbox-ok.json")
STATUS_OUT = os.path.join(OUT_DIR, "status.json")
LINKS_OUT = "LINKS.md"

REPO = os.environ.get("TARGET_REPO", "fenghao0/vbox-jk")
BRANCH = "main"
TIMEOUT = int(os.environ.get("PROBE_TIMEOUT", "10"))
RETRIES = int(os.environ.get("PROBE_RETRIES", "1"))
MAX_RESPONSE_BYTES = 8 * 1024 * 1024
# 同一域名两次请求之间的最小间隔（秒），带抖动，进一步降速
HOST_DELAY = float(os.environ.get("PROBE_HOST_DELAY", "0.3"))
# 兜底：上轮可用、本轮只是超时/连不上的源，继续保留在验活版里，避免一次抖动就掉源
OK_GRACE = os.environ.get("OK_GRACE", "1") not in ("0", "false", "False")

UA = {
    "User-Agent": "Mozilla/5.0 (compatible; CineNest-TVBox-Mirror/1.0)",
    "Accept": "application/json, application/xml, text/xml, */*",
    "Connection": "close",
}
FLAGS = [
    "youku", "qq", "iqiyi", "qiyi", "letv", "sohu",
    "tudou", "pptv", "mgtv", "wasu", "bilibili",
]
VALID_STATUSES = ("JSON", "XML")


# ---------------------------------------------------------------- 数据装载

def normalize_api(api):
    """规范化去重键，不改变写入配置的 API 原文。"""
    api = str(api or "").strip()
    if not api:
        return ""
    try:
        p = urllib.parse.urlsplit(api)
        if p.scheme and p.netloc:
            return urllib.parse.urlunsplit((
                p.scheme.lower(), p.netloc.lower(),
                p.path.rstrip("/"), p.query, ""
            ))
    except ValueError:
        pass
    return api.rstrip("/")


def make_probe_url(api):
    """兼容已有查询参数，正确添加 ac=list。"""
    p = urllib.parse.urlsplit(api)
    query = urllib.parse.parse_qsl(p.query, keep_blank_values=True)
    query = [(k, v) for k, v in query if k.lower() != "ac"]
    query.append(("ac", "list"))
    return urllib.parse.urlunsplit((
        p.scheme, p.netloc, p.path, urllib.parse.urlencode(query), ""
    ))


def load_upstream_repos():
    """从已镜像的 upstream/*.json 提取可独立使用的 type=1 采集源。"""
    import glob
    found, skipped = [], 0
    paths = sorted(glob.glob(os.path.join(UPSTREAM_DIR, "*.json")))
    for path in paths:
        repo = os.path.splitext(os.path.basename(path))[0]
        try:
            with open(path, "r", encoding="utf-8-sig") as f:
                data = json.load(f)
        except (OSError, ValueError) as error:
            print("警告：读取 %s 失败（%s）" % (path, error))
            continue
        conf = data.get("conf") if isinstance(data, dict) else None
        if not isinstance(conf, dict):
            conf = data
        if not isinstance(conf, dict):
            continue
        for item in conf.get("sites") or []:
            if not isinstance(item, dict):
                continue
            api = str(item.get("api") or "").strip()
            if item.get("type") != 1 or not api.lower().startswith(("http://", "https://")):
                skipped += 1
                continue
            found.append({
                "name": "%s·%s" % (repo, str(item.get("name") or repo).strip()),
                "api": api, "hot": 0, "first": "", "group": "单仓",
            })
    print("单仓快照：%d 个文件，提取直连源 %d 个（跳过 type3/非 http %d 个）"
          % (len(paths), len(found), skipped))
    return found


def load_sites():
    with open(SRC, "r", encoding="utf-8-sig") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("上游 cmstv.json 顶层必须是 JSON 对象")
    raw = data.get("sites", [])
    if not isinstance(raw, list):
        raise ValueError("上游 cmstv.json 的 sites 必须是数组")

    collected, seen = [], set()
    skipped_empty = skipped_duplicate = 0
    for item in raw:
        if not isinstance(item, dict):
            continue
        api = str(item.get("api") or "").strip()
        if not api:
            skipped_empty += 1
            continue
        key = normalize_api(api)
        if key in seen:
            skipped_duplicate += 1
            continue
        seen.add(key)
        collected.append({
            "name": str(item.get("name") or api).strip() or api,
            "api": api,
            "hot": int(item.get("hot") or 0),
            "first": str(item.get("first") or ""),
            "group": "采集源",
            "adult": bool(item.get("adult")),
        })

    added = 0
    for item in load_upstream_repos():
        key = normalize_api(item["api"])
        if not key or key in seen:
            continue
        seen.add(key)
        collected.append(item)
        added += 1

    collected.sort(key=lambda s: (-s["hot"], s.get("first") or "9999"))
    sites = []
    for index, item in enumerate(collected, 1):
        sites.append({
            "key": "c%03d" % index,
            "name": item["name"],
            "type": 1,
            "api": item["api"],
            "searchable": 1,
            "quickSearch": 1,
            "filterable": 1,
            "ext": "",
            "group": item["group"],
        })
    return (str(data.get("updated") or ""), len(raw), sites,
            skipped_empty, skipped_duplicate, added)


def host_of(api):
    try:
        return (urllib.parse.urlsplit(api).netloc or "").lower() or "_"
    except ValueError:
        return "_"


# ---------------------------------------------------------------- 验活

def backoff(attempt):
    time.sleep(0.5 * (2 ** attempt) + random.uniform(0, 0.3))


def check_response(body):
    body = body.lstrip("\ufeff \r\n\t")
    if not body:
        return "EMPTY"
    if body.startswith("{") or body.startswith("["):
        try:
            obj = json.loads(body)
        except (json.JSONDecodeError, ValueError):
            return "INVALID_JSON"
        if isinstance(obj, dict) and ("list" in obj or "class" in obj):
            return "JSON"
        return "INVALID_JSON"
    if body.startswith("<"):
        # 先剥掉 XML/HTML 注释与声明，再判断是不是网页。
        # 很多源站返回 <!--数字--> <!DOCTYPE html> ...（Cloudflare 类挑战页或
        # 广告跳转页），只看前 256 字节会被注释头挡住，误判成 INVALID_XML。
        head = body[:2048]
        head = re.sub(r"<!--.*?-->", "", head, flags=re.S).lstrip()
        if head[:9].lower().startswith("<!doctype"):
            head = head[9:].lstrip()
        lowered = head[:512].lower()
        if lowered.startswith(("html", "<html")):
            return "HTML"
        if any(marker in lowered for marker in (
                "<title>", "<meta ", "<body", "</head>", "javascript")):
            return "HTML"
        try:
            root = ET.fromstring(body)
        except ET.ParseError:
            return "INVALID_XML"
        for node in root.iter():
            if isinstance(node.tag, str) and node.tag.split("}")[-1].lower() == "list":
                return "XML"
        return "INVALID_XML"
    return "UNKNOWN"


def probe(site):
    """返回 (site, status, ms, error)。"""
    api = site["api"]
    started = time.monotonic()
    last_error = ""
    try:
        parts = urllib.parse.urlsplit(api)
        if parts.scheme.lower() not in ("http", "https") or not parts.netloc:
            return site, "INVALID_URL", 0, "scheme/netloc 非法"
        url = make_probe_url(api)
    except (TypeError, ValueError) as error:
        return site, "INVALID_URL", 0, str(error)[:160]

    for attempt in range(RETRIES + 1):
        try:
            request = urllib.request.Request(url, headers=UA, method="GET")
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                status = getattr(response, "status", 200)
                if status != 200:
                    result = "HTTP_%s" % status
                else:
                    body = response.read(MAX_RESPONSE_BYTES + 1)
                    if len(body) > MAX_RESPONSE_BYTES:
                        return site, "TOO_LARGE", int((time.monotonic() - started) * 1000), ""
                    charset = response.headers.get_content_charset() or "utf-8"
                    result = check_response(body.decode(charset, errors="replace"))
                    return site, result, int((time.monotonic() - started) * 1000), ""
            if attempt < RETRIES and (result in ("HTTP_408", "HTTP_425", "HTTP_429")
                                      or result.startswith("HTTP_5")):
                backoff(attempt)
                continue
            return site, result, int((time.monotonic() - started) * 1000), ""
        except urllib.error.HTTPError as error:
            code = error.code
            last_error = "HTTP %s" % code
            if attempt < RETRIES and (code in (408, 425, 429) or code >= 500):
                backoff(attempt)
                continue
            return site, "HTTP_%s" % code, int((time.monotonic() - started) * 1000), last_error
        except (socket.timeout, TimeoutError):
            last_error = "超时（%ss）" % TIMEOUT
            if attempt < RETRIES:
                backoff(attempt)
                continue
            return site, "TIMEOUT", int((time.monotonic() - started) * 1000), last_error
        except urllib.error.URLError as error:
            reason = str(getattr(error, "reason", error)).lower()
            last_error = str(getattr(error, "reason", error))[:160]
            if attempt < RETRIES:
                backoff(attempt)
                continue
            if "timed out" in reason or "timeout" in reason:
                return site, "TIMEOUT", int((time.monotonic() - started) * 1000), last_error
            return site, "CONNECTION_ERROR", int((time.monotonic() - started) * 1000), last_error
        except http.client.IncompleteRead:
            last_error = "响应不完整"
            if attempt < RETRIES:
                backoff(attempt)
                continue
            return site, "INCOMPLETE_RESPONSE", int((time.monotonic() - started) * 1000), last_error
        except Exception as error:  # noqa: BLE001 - 单源异常不能中断整轮
            last_error = str(error)[:160]
            if attempt < RETRIES:
                backoff(attempt)
                continue
            return site, "ERROR", int((time.monotonic() - started) * 1000), last_error

    return site, "ERROR", int((time.monotonic() - started) * 1000), last_error


def probe_all(sites):
    """同域名串行、不同域名并行；返回值与 sites 顺序一一对应。"""
    buckets = defaultdict(list)
    for index, site in enumerate(sites):
        buckets[host_of(site["api"])].append(index)

    results = {}

    def run_host(indices):
        out = []
        for position, index in enumerate(indices):
            if position and HOST_DELAY > 0:
                time.sleep(HOST_DELAY + random.uniform(0, HOST_DELAY))
            out.append((index, probe(sites[index])))
        return out

    hosts = list(buckets.values())
    # 域名多时并行域名数也跟着涨，但每个域名内部仍然是串行
    workers = max(1, min(os.cpu_count() or 8, 32, len(hosts)))
    total = len(sites)
    done = 0
    with cf.ThreadPoolExecutor(max_workers=workers) as executor:
        for chunk in executor.map(run_host, hosts):
            for index, result in chunk:
                results[index] = result
                done += 1
                print("[%d/%d] %-40s %s" % (done, total,
                                            sites[index]["name"][:40], result[1]))

    return [results[i] for i in range(len(sites))]


# ---------------------------------------------------------------- 状态与产物

def load_previous_status():
    """读取上一轮跟踪快照：{key: {...}}，缺失时返回空。"""
    if not os.path.exists(STATUS_OUT):
        return {}
    try:
        with open(STATUS_OUT, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return {}
    previous = {}
    for item in (data.get("sites") or []):
        if not isinstance(item, dict):
            continue
        key = normalize_api(item.get("api"))
        if key:
            previous[key] = item
    return previous


def build_status(updated, results, previous):
    now = datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=8)))
    entries = []
    for site, status, ms, error in results:
        api = site.get("api", "")
        key = normalize_api(api)
        old = previous.get(key, {})
        ok = status in VALID_STATUSES
        prev_ok_runs = int(old.get("ok_runs") or 0)
        prev_runs = int(old.get("runs") or 0)
        prev_streak_fail = int(old.get("fail_streak") or 0)
        entries.append({
            "name": site.get("name") or api,
            "api": api,
            "group": site.get("group", ""),
            "status": status,
            "ok": ok,
            "ms": ms,
            "error": error,
            "runs": prev_runs + 1,
            "ok_runs": prev_ok_runs + (1 if ok else 0),
            # 历史健康度：成功次数 / 总次数
            "ok_rate": round((prev_ok_runs + (1 if ok else 0)) / (prev_runs + 1), 3),
            "fail_streak": 0 if ok else prev_streak_fail + 1,
            "last_ok": now.isoformat() if ok else old.get("last_ok", ""),
            "last_checked": now.isoformat(),
        })
    ok_count = sum(1 for e in entries if e["ok"])
    return {
        "generated_at": now.isoformat(),
        "generated_at_text": now.strftime("%Y-%m-%d %H:%M:%S"),
        "upstream_updated": updated or "",
        "total": len(entries),
        "ok": ok_count,
        "failed": len(entries) - ok_count,
        "ok_rate": round(ok_count / len(entries), 4) if entries else 0,
        "sites": entries,
    }


def build(sites, name):
    return {"name": name, "spider": "", "wallpaper": "",
            "sites": sites, "lives": [], "parses": [], "flags": FLAGS}


def save_json(path, data):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    temp_path = path + ".tmp"
    with open(temp_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(temp_path, path)


def md_cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def save_links(status, results, previously_ok):
    now = datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=8)))
    ok_entries = [e for e in status["sites"] if e["ok"]]
    failed = [(site, st, err) for site, st, _ms, err in results if st not in VALID_STATUSES]
    base = "https://cdn.jsdelivr.net/gh/%s@%s" % (
        REPO, BRANCH)
    raw = "https://raw.githubusercontent.com/%s/%s" % (
        REPO, BRANCH)
    fence = "```"

    lines = [
        "# TVBox 配置地址（自动生成）",
        "",
        "生成时间：%s (UTC+8)　上游数据更新：%s" % (
            now.strftime("%Y-%m-%d %H:%M"), status["upstream_updated"] or "未知"),
        "",
        "源数量：去重后共 **%d** 个，本轮可用 **%d** 个，不可用 **%d** 个，可用率 **%.1f%%**。" % (
            status["total"], status["ok"], status["failed"], status["ok_rate"] * 100),
        "",
        "## 推荐：验活版",
        "",
        fence, base + "/config/tvbox-ok.json", fence,
        "",
        "## 全量版（包含暂时不可用的源）",
        "",
        fence, base + "/config/tvbox-all.json", fence,
        "",
        "## 跟踪快照（机器可读）",
        "",
        fence, base + "/config/status.json", fence,
        "",
        "## GitHub 原始直链（备用）",
        "",
        fence, raw + "/config/tvbox-ok.json", fence,
        "",
        "## 更新与验活说明",
        "",
        "- 每天 4 次（北京 07:00 / 12:00 / 18:00 / 23:00）在本机同步上游并验活，结果推送到本仓库。",
        "- 验活口径：请求接口 `?ac=list`，解析出 CMS JSON（含 list/class）或 XML（含 list 节点）才算通过。",
        "- 同一 API 只测一次；同一域名的源串行探测，避免触发源站限速。",
        "- 超时 %ds，重试 %d 次；网络超时、HTTP 错误、HTML 页面均判为不可用。" % (TIMEOUT, RETRIES),
        "",
        "## 本轮可用源（%d）" % len(ok_entries),
        "",
        "| # | 名称 | API | 响应 | 历史可用率 |",
        "|---|---|---|---|---|",
    ]
    for index, entry in enumerate(sorted(ok_entries, key=lambda e: -e["ok_rate"]), 1):
        api = str(entry["api"]).replace("|", "%7C")
        lines.append("| %d | %s | `%s` | %dms | %.0f%% |" % (
            index, md_cell(entry["name"]), api, entry["ms"], entry["ok_rate"] * 100))

    lines.extend(["", "## 本轮未通过验活（%d）" % len(failed), "",
                  "| 源 | 结果 | 原因 |", "|---|---|---|"])
    if failed:
        for site, st, err in failed:
            lines.append("| %s | %s | %s |" % (md_cell(site["name"]), st, md_cell(err or "-")))
    else:
        lines.append("| 无 | - | - |")

    now_ok = {normalize_api(e["api"]) for e in ok_entries}
    newly_ok = [e for e in ok_entries
                if normalize_api(e["api"]) not in previously_ok]
    newly_failed = [(site, st) for site, st, _ms, _err in results
                    if st not in VALID_STATUSES and normalize_api(site["api"]) in previously_ok]
    # 兜底：本轮暂停但历史可用率高 → 复核时段再测一次，减少“一次抖动误杀”
    recovering = sorted(
        (e for e in status["sites"]
         if not e["ok"] and e["ok_rate"] >= 0.5 and e["fail_streak"] >= 1
         and normalize_api(e["api"]) not in now_ok),
        key=lambda e: -e["ok_rate"])[:5]
    lines.extend(["", "## 与上一轮相比", "",
                  "新增可用 **%d** 个；本轮失效 **%d** 个（相对上轮验活版）。" % (
                      len(newly_ok), len(newly_failed)), ""])
    for heading, entries in (("新增可用", [e["name"] + "  " + e["api"] for e in newly_ok]),
                             ("本轮失效", ["%s  %s" % (s["name"], s["api"]) for s, _ in newly_failed])):
        lines.extend(["### " + heading, ""])
        lines.extend(["- " + x for x in entries] if entries else ["- 无"])
        lines.append("")

    if recovering:
        lines.extend(["## 复核建议（本轮失败但历史可用率高）", "",
                      "下一轮开始时先单独重测这几个，确认是永久失效还是临时抖动：", ""])
        for entry in recovering:
            lines.append("- **%s**（历史可用率 %.0f%%，连续失败 %d 次） `%s`" % (
                entry["name"], entry["ok_rate"] * 100, entry["fail_streak"],
                str(entry["api"]).replace("|", "%7C")))
        lines.append("")

    if os.environ.get("GITHUB_STEP_SUMMARY"):
        try:
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
                f.write("\n".join(lines) + "\n")
        except OSError as error:
            print("写 Step Summary 失败：%s" % error)

    with open(LINKS_OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))


# ---------------------------------------------------------------- 主流程

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    updated, total, sites, skipped_empty, skipped_dup, added = load_sites()
    previous = load_previous_status()

    hosts = {host_of(s["api"]) for s in sites}
    print("=" * 60)
    print("影视壳源跟踪　上游更新时间：%s" % (updated or "未知"))
    print("上游原始 %d 条，去重后 %d 条（单仓新增 %d），跳过空 %d / 重复 %d"
          % (total, len(sites), added, skipped_empty, skipped_dup))
    print("涉及域名 %d 个；同域名串行（间隔 %.1fs），超时 %ds，重试 %d 次"
          % (len(hosts), HOST_DELAY, TIMEOUT, RETRIES))
    print("=" * 60)

    save_json(ALL_OUT, build(sites, "CineNest 全量采集源"))
    print("[完成] %s" % ALL_OUT)

    started = time.monotonic()
    results = probe_all(sites)
    print("[验证] 全部完成，用时 %.1fs" % (time.monotonic() - started))

    ok_sites = [site for site, st, _ms, _e in results if st in VALID_STATUSES]
    if OK_GRACE:
        rescued = 0
        kept = list(ok_sites)
        ok_keys = {normalize_api(s["api"]) for s in ok_sites}
        for site, st, _ms, _e in results:
            key = normalize_api(site["api"])
            if key in ok_keys:
                continue
            old = previous.get(key)
            if st in ("TIMEOUT", "CONNECTION_ERROR", "INCOMPLETE_RESPONSE") \
                    and old and old.get("ok"):
                kept.append(site)
                rescued += 1
        ok_sites = kept
        print("[兜底] 临时失败但上轮可用的源保留 %d 个" % rescued)

    previously_ok = {k for k, v in previous.items() if v.get("ok")}
    status = build_status(updated, results, previous)

    save_json(OK_OUT, build(ok_sites, "CineNest 验活版"))
    save_json(STATUS_OUT, status)
    save_links(status, results, previously_ok)

    print()
    print("=" * 60)
    print("验活版源数量：%d / %d（可用率 %.2f%%）"
          % (len(ok_sites), len(sites), len(ok_sites) * 100.0 / len(sites) if sites else 0))
    print("输出：%s / %s / %s / %s" % (ALL_OUT, OK_OUT, STATUS_OUT, LINKS_OUT))
    print("=" * 60)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as error:  # noqa: BLE001
        print("[跟踪失败] %s" % error, file=sys.stderr)
        sys.exit(1)
