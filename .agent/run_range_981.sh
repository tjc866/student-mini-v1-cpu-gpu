#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
APP=$VX/build/tests/regression/w8a8ops
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd "$APP" || exit 1
python3 - <<'PY'
from pathlib import Path
d = Path('inputs.bin').read_bytes()
Path('input_range.bin').write_bytes(d[970*1936:992*1936])
print('22 records written')
PY
LD_LIBRARY_PATH="$VX/build/sw/runtime:$LD_LIBRARY_PATH" VORTEX_DRIVER=rtlsim \
  timeout 600 ./w8a8ops -w -f input_range.bin -o result-range.txt 2>&1 | tail -2
python3 - <<'PY'
import json
from pathlib import Path
root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
ours = (root/'sources/third_party/src/vortex/build/tests/regression/w8a8ops/result-range.txt').read_text().splitlines()
gold = [json.loads(l) for l in (root/'data/golden/vectors.jsonl').read_text().splitlines()]
bad = 0
for k, rec in enumerate(range(970, 992)):
    ob = [int(x) for x in ours[k].split()[12:20]]
    gb = [x & 0xFFFF for x in gold[rec]['golden']['output_bits'][:8]]
    if ob != gb:
        bad += 1
        print('MISMATCH rec', rec, 'ours', ob, 'gold', gb)
print('bad', bad, 'of 22')
PY
