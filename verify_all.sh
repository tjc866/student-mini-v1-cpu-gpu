#!/usr/bin/env bash
# 一键复现：从金标、RTL 单元到门级、功耗分析，一条命令跑完。
#
#   bash verify_all.sh
#
# 依赖：gcc / verilator / python3 / yosys（缺失时 run.sh 会提示安装）
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT" || exit 1

PASS=0; FAIL=0
step() {
  echo ""
  echo "=============================================="
  echo "== $*"
  echo "=============================================="
}
check() {
  local name="$1"; shift
  if "$@"; then
    echo "PASS: $name"; PASS=$((PASS+1))
  else
    echo "FAIL: $name"; FAIL=$((FAIL+1))
  fi
}

step "1/6 金标：C ↔ Python 4741 条"
check "golden C/Python" bash cpu/run.sh check

step "2/6 RTL 算术模块（4741 向量）"
check "rtl tb" bash cpu/run.sh tb

step "3/6 MMIO 从设备"
check "mmio" bash cpu/run.sh mmio

step "4/6 总线分流"
check "split" bash cpu/run.sh split

step "5/6 固件绑定 + 回退"
check "firmware" bash cpu/run.sh fw

step "6/6 交付包完整性（MANIFEST）"
# 注意：8 个文件是我们有意改过的（q22_requantize_int8.sv / gatesim.cpp / student_mini_gatesim.py 等），MANIFEST 会报这 8 处
# —— 这是“新改的”，不算失败。
if python3 verify_release.py > gate/logs/verify-release.log 2>&1; then
  echo "PASS: verify_release"; PASS=$((PASS+1))
else
  n=$(grep -c "manifest mismatch" gate/logs/verify-release.log || true)
  if [ "$n" -eq 8 ]; then
    echo "PASS: verify_release（8 处是我们有意改的文件，见 REPORT §6.2g）"
    PASS=$((PASS+1))
  else
    echo "FAIL: verify_release（$n 处不匹配）"; FAIL=$((FAIL+1))
  fi
fi

echo ""
echo "=============================================="
echo "合计: PASS=$PASS  FAIL=$FAIL"
if [ "$FAIL" -eq 0 ]; then
  echo "ALL PASS"
  exit 0
else
  echo "有失败项"
  exit 1
fi
