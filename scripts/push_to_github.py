# -*- coding: utf-8 -*-
"""把跟踪产物推送到 GitHub 仓库（只用 GitHub Contents API，无需 git）。

为什么不用 git：本机没有安装 git/gh，且工作区路径含中文，
用 Contents API 逐文件 PUT 更稳，也不依赖本机凭据管理器。

Token 来源（按优先级）：
  1. 环境变量 GH_TOKEN / GITHUB_TOKEN
  2. 工作区内的凭据文件（默认 <工作区>/.secrets/github-token.txt，
     与仓库目录同级、在仓库之外，避免 token 进版本库）

用法：
  python scripts/push_to_github.py            # 推送全部产物
  python scripts/push_to_github.py --dry-run  # 只打印将要推送的文件
"""
from __future__ import annotations

import base64
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

REPO = os.environ.get("TARGET_REPO", "fenghao0/vbox-jk")
BRANCH = os.environ.get("TARGET_BRANCH", "main")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOKEN_FILE = os.environ.get(
    "GH_TOKEN_FILE",
    os.path.join(os.path.dirname(ROOT), ".secrets", "github-token.txt"),
)

# 仓库里需要保持最新的文件（相对路径）
FILES = [
    "config/tvbox-ok.json",
    "config/tvbox-all.json",
    "config/status.json",
    "LINKS.md",
    "cmstv.json",
    "data/run-log.txt",
]
# 只在本地保留、不推送的：data/seed.json、data/history/*（体积与隐私考虑）

API = "https://api.github.com"
UA = "dsh-vbox-jk-tracker/1.0"


def read_token():
    token = (os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or "").strip()
    if token:
        return token, "环境变量"
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, encoding="utf-8-sig") as f:
            token = f.read().strip()
        if token:
            return token, TOKEN_FILE
    return "", ""


def request(url, token, method="GET", payload=None, timeout=30):
    data = None
    headers = {
        "Authorization": "token " + token,
        "User-Agent": UA,
        "Accept": "application/vnd.github+json",
    }
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read()
        return resp.status, (json.loads(body) if body else {})


def get_sha(token, path):
    url = "%s/repos/%s/contents/%s?ref=%s" % (
        API, REPO, urllib.parse.quote(path), BRANCH)
    try:
        _, data = request(url, token)
        return data.get("sha")
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def put_file(token, path, content_bytes, message):
    sha = get_sha(token, path)
    payload = {
        "message": message,
        "content": base64.b64encode(content_bytes).decode("ascii"),
        "branch": BRANCH,
    }
    if sha:
        payload["sha"] = sha
    url = "%s/repos/%s/contents/%s" % (API, REPO, urllib.parse.quote(path))
    status, data = request(url, token, method="PUT", payload=payload)
    return status, (data.get("commit") or {}).get("sha", "")[:8], bool(sha)


def main():
    dry = "--dry-run" in sys.argv
    token, source = read_token()
    if not token:
        print("[错误] 找不到 GitHub token。", file=sys.stderr)
        print("  请设置环境变量 GH_TOKEN，或写入 %s" % TOKEN_FILE, file=sys.stderr)
        return 2

    print("[凭据] 来源：%s　仓库：%s" % (source if source != "环境变量" else "GH_TOKEN 环境变量", REPO))

    todo = []
    for rel in FILES:
        full = os.path.join(ROOT, rel)
        if not os.path.exists(full):
            print("[跳过] %s（不存在）" % rel)
            continue
        todo.append((rel, full))

    if dry:
        for rel, full in todo:
            print("[dry] %-28s %8d B" % (rel, os.path.getsize(full)))
        return 0

    status_text = ""
    status_path = os.path.join(ROOT, "config", "status.json")
    if os.path.exists(status_path):
        with open(status_path, encoding="utf-8") as f:
            st = json.load(f)
        status_text = "%s 可用 %d/%d" % (
            st.get("generated_at_text", ""), st.get("ok", 0), st.get("total", 0))

    failed = 0
    for rel, full in todo:
        with open(full, "rb") as f:
            content = f.read()
        message = "chore: 更新跟踪产物 %s%s" % (
            rel, ("　" + status_text) if status_text else "")
        for attempt in range(3):
            try:
                status, sha, updated = put_file(token, rel, content, message)
                print("[推送] %-28s %s %s" % (
                    rel, status, "更新 " + sha if updated else "新建 " + sha))
                break
            except urllib.error.HTTPError as error:
                detail = error.read().decode("utf-8", "replace")[:200]
                if error.code in (409, 422) and attempt < 2:
                    time.sleep(1.5 * (attempt + 1))  # sha 竞争，重取后重试
                    continue
                print("[失败] %-28s HTTP %s %s" % (rel, error.code, detail), file=sys.stderr)
                failed += 1
                break
            except Exception as error:  # noqa: BLE001
                if attempt < 2:
                    time.sleep(1.5 * (attempt + 1))
                    continue
                print("[失败] %-28s %s" % (rel, error), file=sys.stderr)
                failed += 1
                break

    print("[结果] 推送 %d 个文件，失败 %d 个" % (len(todo) - failed, failed))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
