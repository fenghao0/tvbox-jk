# -*- coding: utf-8 -*-
"""一轮完整跟踪：同步上游 → 验活 → 归档历史 → 生成产物。

供 DSH 定时任务调用，也可手动运行。

与 probe_sources.py 的分工：
  - probe_sources.py  纯验活，单次调用只跑一轮
  - run_track.py      编排：串起同步、验活、历史归档、日志

用法：
  python scripts/run_track.py              # 正常一轮
  python scripts/run_track.py --no-sync    # 跳过上游同步（用现有 cmstv.json）
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PY = sys.executable

HISTORY_DIR = os.path.join(ROOT, "data", "history")
STATUS = os.path.join(ROOT, "config", "status.json")
RUN_LOG = os.path.join(ROOT, "data", "run-log.txt")
KEEP_LOG_LINES = 500


def now_text():
    return datetime.now(timezone.utc).astimezone(
        timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S")


def run(script, *args):
    cmd = [PY, os.path.join(HERE, script), *args]
    print("[运行] %s %s" % (script, " ".join(args)))
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    result = subprocess.run(cmd, cwd=ROOT, env=env,
                            capture_output=True, text=True,
                            encoding="utf-8", errors="replace")
    tail = (result.stdout or "").strip().splitlines()
    for line in tail[-8:]:
        print("  " + line)
    if result.returncode != 0:
        print((result.stderr or "")[-800:], file=sys.stderr)
    return result.returncode, result.stdout or ""


def archive_history():
    """把本轮 status.json 归档到 data/history/，只留最近 5 份。"""
    if not os.path.exists(STATUS):
        return None
    os.makedirs(HISTORY_DIR, exist_ok=True)
    try:
        with open(STATUS, encoding="utf-8") as f:
            data = json.load(f)
        stamp = str(data.get("generated_at_text") or now_text()).replace(":", "").replace(" ", "-")
    except Exception:  # noqa: BLE001
        stamp = now_text().replace(":", "").replace(" ", "-")
    target = os.path.join(HISTORY_DIR, "status-%s.json" % stamp)
    shutil.copy2(STATUS, target)

    snaps = sorted(f for f in os.listdir(HISTORY_DIR) if f.startswith("status-"))
    for old in snaps[:-5]:
        try:
            os.remove(os.path.join(HISTORY_DIR, old))
        except OSError:
            pass
    return target


def append_log(line):
    os.makedirs(os.path.dirname(RUN_LOG), exist_ok=True)
    lines = []
    if os.path.exists(RUN_LOG):
        with open(RUN_LOG, encoding="utf-8") as f:
            lines = f.read().splitlines()
    lines.append(line)
    # 保留表头两行 + 最近 N 条
    header = lines[:2] if lines and lines[0].startswith("#") else []
    body = [x for x in lines if x not in header]
    body = body[-KEEP_LOG_LINES:]
    with open(RUN_LOG, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(header + body) + "\n")


def main():
    started = now_text()
    print("=" * 56)
    print("vbox-jk 跟踪　%s" % started)
    print("=" * 56)

    sync_ok = "skipped"
    if "--no-sync" not in sys.argv:
        code, _ = run("sync_upstream.py")
        sync_ok = "ok" if code == 0 else "fail"
        if code != 0:
            print("[警告] 上游同步失败，继续用现有清单验活")

    code, _ = run("probe_sources.py")
    if code != 0:
        append_log("%s\t失败\t上游同步=%s" % (started, sync_ok))
        print("[失败] 验活未完成，本轮作废", file=sys.stderr)
        return 1

    snap = archive_history()
    with open(STATUS, encoding="utf-8") as f:
        status = json.load(f)
    line = "%s\t可用 %d/%d (%.1f%%)\t兜底 %d\t上游同步=%s" % (
        started, status["ok"], status["total"],
        (status["ok"] / status["total"] * 100) if status["total"] else 0,
        sum(1 for e in status["sites"] if not e["ok"] and e.get("last_ok")),
        sync_ok)
    append_log(line)
    print()
    print("[完成] %s" % line)
    if snap:
        print("[归档] %s" % os.path.relpath(snap, ROOT))

    # 推送：只要验活成功就推（即使部分源不可用，产物本身是有效的）
    if "--no-push" in sys.argv:
        print("[跳过] 按参数要求不推送")
        return 0
    push_code, push_out = run("push_to_github.py")
    if push_code != 0:
        append_log("%s\t推送失败" % started)
        print("[警告] 产物已生成但推送失败，下轮会自动重试", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
