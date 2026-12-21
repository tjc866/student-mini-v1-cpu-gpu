#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
APP=$VX/build/tests/regression/w8a8ops
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd "$APP" || exit 1
python3 - <<'PY'
from pathlib import Path
p = Path('inputs.bin')
d = p.read_bytes()
Path('input_981.bin').write_bytes(d[981*1936:982*1936])
print('written', 1936)
PY
LD_LIBRARY_PATH="$VX/build/sw/runtime:$LD_LIBRARY_PATH" VORTEX_DRIVER=rtlsim \
  timeout 600 ./w8a8ops -w -f input_981.bin -o result-981.txt 2>&1 | tail -3
echo "--- result:"
head -1 result-981.txt
echo "--- golden bits:"
python3 - <<'PY'
import json
d = json.loads(open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/data/golden/vectors.jsonl').read().splitlines()[981])
print([x & 0xFFFF for x in d['golden']['output_bits'][:8]])
PY
