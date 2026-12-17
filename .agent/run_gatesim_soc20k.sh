#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
# make a short trace: header + lines up to cycle 20000
python3 - <<'EOF'
from pathlib import Path
src = Path('gate/soc/soc_trace.txt')
dst = Path('gate/soc/soc_trace_20k.txt')
N = 20000
out = []
for line in src.open():
    if line.startswith('L '):
        out.append(line); continue
    parts = line.split()
    if len(parts) >= 2 and parts[1].isdigit() and int(parts[1]) <= N:
        out.append(line)
    elif len(parts) >= 2 and parts[1].isdigit() and int(parts[1]) > N:
        break
dst.write_text(''.join(out))
print('lines', len(out))
EOF
rm -rf gate/out-soc20k && mkdir -p gate/out-soc20k
cd "$ROOT/gate" || exit 1
timeout -k 10 600 "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc2/program.txt" \
  "$ROOT/gate/work/program-soc2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  "$ROOT/gate/out-soc20k" --mismatch-log 5 2>&1 | tail -12
echo "--- out ---"
ls "$ROOT/gate/out-soc20k"
