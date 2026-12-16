#!/usr/bin/env bash
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/build || exit 1
CONFIGS="-DVX_CFG_EXT_W8A8_ENABLE" timeout 600 ./ci/blackbox.sh --driver=rtlsim --app=w8a8ops > /tmp/bb.log 2>&1
echo "rc=$?"
grep -nE "%Error|error:" /tmp/bb.log | head -20
