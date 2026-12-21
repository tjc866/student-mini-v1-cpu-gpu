#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
VXRTL=$VX/hw/rtl
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd "$ROOT" || exit 1
# 1) 恢复 A 方案状态（687feee）
git checkout 687feee -- gpu/rtl/w8a8_lane.sv sources/shared/rtl/w8a8_mmio.sv sources/shared/rtl/int32_scale_to_q5_11_pipe.sv sources/shared/rtl/q22_requantize_int8_pipe.sv 2>/dev/null
for f in hw/rtl/core/w8a8_lane.sv hw/rtl/core/VX_alu_muldiv.sv hw/rtl/VX_platform.vh hw/rtl/core/int32_scale_to_q5_11_pipe.sv hw/rtl/core/q22_requantize_int8_pipe.sv; do
  git show 687feee:sources/third_party/src/vortex/$f > "$VX/$f" 2>/dev/null || echo "MISS $f"
done
grep -c 'LATENCY_IMUL    19' "$VX/hw/rtl/VX_platform.vh"
echo "restored 687feee state"
# 2) 重建 app（正确方式：clean + make）
cd "$VX/build" || exit 1
make -C tests/regression/w8a8ops clean >/dev/null 2>&1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DCOURSE_W8A8_GPU=1" timeout 1800 make -C tests/regression/w8a8ops > /tmp/mk_ops.log 2>&1
echo "make rc=$?"
tail -2 /tmp/mk_ops.log
