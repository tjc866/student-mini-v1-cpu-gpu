#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== 含 未做/未完成/未做/未 的行 ==="
grep -nE '未做|未完成|未测|未验证|未接|未跑|未干|没做|没有做|❌' cpu/REPORT.md | head -60
