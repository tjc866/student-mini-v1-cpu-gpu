#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
# 1) 组合 lane
git -C "$ROOT" show 8bb40b3:gpu/rtl/w8a8_lane.sv > "$ROOT/gpu/rtl/w8a8_lane.sv"
cp "$ROOT/gpu/rtl/w8a8_lane.sv" "$VX/hw/rtl/core/w8a8_lane.sv"
echo "comb lane restored"
# 2) VX_alu_muldiv: 保留 LATENCY_IMUL=19，但 w8a8 结果走 mul_result_out（发出时采样）
python3 - <<'PY'
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/rtl/core/VX_alu_muldiv.sv')
t = p.read_text()
t = t.replace('.LATENCY (19)', '.LATENCY (1)')
t = t.replace('.in_valid_i   (execute_if.valid && is_w8a8_op && execute_if.ready),',
              '.in_valid_i   (execute_if.valid && is_w8a8_op),')
t = t.replace('assign mul_result_final[i] = is_w8a8_d ? w8a8_result[i] : mul_result_out[i];',
              'assign mul_result_final[i] = mul_result_out[i];')
p.write_text(t)
print('E1 edits applied')
PY
# 3) 重建 rtlsim 模型
cd "$VX/build" || exit 1
export CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE -DCOURSE_W8A8_GPU=1"
timeout 1800 make -C sw/runtime/rtlsim > /tmp/mk_rtlsim_e1.log 2>&1
echo "rtlsim rc=$?"
ls -lt sw/runtime/librtlsim.so | head -1
