#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd "$VX/build" || exit 1
# 1) 小输入：前 12 个用例
head -c $((1936*12)) tests/regression/w8a8ops/inputs.bin > tests/regression/w8a8ops/inputs_small.bin 2>/dev/null || true
ls -l tests/regression/w8a8ops/inputs.bin
python3 - <<'PY'
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/build/tests/regression/w8a8ops/inputs.bin')
d = p.read_bytes()
Path(str(p).replace('inputs.bin', 'inputs_small.bin')).write_bytes(d[:1936*12])
print('small input written', 1936*12)
PY
cp tests/regression/w8a8ops/inputs.bin tests/regression/w8a8ops/inputs_full.bin
cp tests/regression/w8a8ops/inputs_small.bin tests/regression/w8a8ops/inputs.bin
# 2) 重建 + 跑（12 个用例）
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE" timeout 1800 ./ci/blackbox.sh --driver=rtlsim --app=w8a8ops > /tmp/bb_small.log 2>&1
echo "rc=$?"
tail -8 /tmp/bb_small.log
# 3) 恢复完整输入
cp tests/regression/w8a8ops/inputs_full.bin tests/regression/w8a8ops/inputs.bin
echo "--- result lines:"
wc -l tests/regression/w8a8ops/ops-result.txt
head -3 tests/regression/w8a8ops/ops-result.txt
