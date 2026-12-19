#!/usr/bin/env bash
# 手动把提交版报告 + 完整版报告同步到桌面（.git/hooks/post-commit 每次提交也会自动做）
set -uo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
DESK="/mnt/c/Users/田家臣/Desktop"
cp "$ROOT/优化最终报告-技术交底书.md" "$DESK/优化最终报告-技术交底书.md"
cp "$ROOT/cpu/REPORT.md" "$DESK/REPORT-完整版.md"
mkdir -p "$DESK/figures"
cp -r "$ROOT/cpu/figures/." "$DESK/figures/"
echo "synced to $DESK"
ls -l "$DESK"/优化最终报告-技术交底书.md "$DESK"/REPORT-完整版.md
