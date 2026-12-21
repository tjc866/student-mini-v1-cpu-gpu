#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/sources/third_party/src/vortex" || exit 1
git status --short | head -20
echo "--- commit"
git add -A hw/rtl tests/regression/w8a8ops 2>/dev/null
git -c user.email=agent@local -c user.name=agent commit -q -m "w8a8: 流水 w8a8_lane(19 拍) + VX_alu_muldiv A 方案集成(LATENCY_IMUL=19, is_w8a8_d 末端选结果) + pipe 源文件" 2>&1 | tail -2
git log --oneline -1
