#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
export PATH="$PWD/sources/.venv/bin:$PATH"
PY=sources/.venv/bin/python3
# 等待后台循环写出"全部完成"
for i in $(seq 1 180); do
    if grep -q "全部完成" gate/logs/nano-rest2.txt 2>/dev/null; then break; fi
    sleep 60
done
"$PY" - > gate/logs/nano-final-12.txt 2>&1 <<'PY'
import json, re
from pathlib import Path
root = Path("/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu")
recs = json.loads((root/"data/nano/sessions.json").read_text())["cpu"]["sessions"]
want = {}
for s in recs:
    want.setdefault(tuple(s["tokens"]), []).append(s["question"])
files = sorted((root/"gate/logs").glob("nano-console-*.log"))
ok = bad = 0
print(f"会话存档数: {len(files)}\n")
for f in files:
    toks = tuple(int(m) for m in re.findall(r"STUDENT_NATIVE_TOKEN step=\d+ token=(\d+)", f.read_text(errors="replace")))
    q = want.get(toks)
    tag = f.name.replace("nano-console-","").replace(".log","")[:8]
    if q:
        ok += 1; print(f"  {tag}  PASS   {q[0]}   tokens={list(toks)}")
    else:
        bad += 1; print(f"  {tag}  MISMATCH  tokens={list(toks)}")
print(f"\n一致: {ok}   不一致: {bad}   合计: {len(files)}")
PY
cat gate/logs/nano-final-12.txt
