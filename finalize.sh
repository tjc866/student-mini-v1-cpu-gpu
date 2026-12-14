#!/usr/bin/env bash
# 收尾提交：把 CPU/GPU 的代码、文档、证据一起入库（排除构建产物与超大日志）。
#
# 用法：bash finalize.sh
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT" || exit 1

# 2.6 MB 的安装日志不入库
grep -q "toolchain-install.log" .gitignore 2>/dev/null || echo "gpu/evidence/toolchain-install.log" >> .gitignore

git add cpu/ gpu/ \
        sources/third_party/src/vortex/tests/regression/w8a8 \
        sources/third_party/src/vortex/hw/rtl/core \
        sources/third_party/src/vortex/hw/rtl/VX_gpu_pkg.sv \
        sources/software sources/integration sources/shared \
        -- ':!**/obj_dir*' ':!gpu/evidence/toolchain-install.log' 2>/dev/null

echo "=== 将要提交的文件 ==="
git status --short | head -25
echo
echo "=== 提交 ==="
git commit -m "GPU：w8a8 指令端到端 PASSED（1024/4096 点）；指数扫描测试；测试参考修正 ×2048；CPU 1.324× 定稿"
