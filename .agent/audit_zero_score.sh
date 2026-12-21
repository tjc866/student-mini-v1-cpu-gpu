#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 0 分 / 未测 / 没有测 的行 ==="
grep -nE '0 分|未测|没有测|没测|未验证|❌' cpu/REPORT.md | head -40
