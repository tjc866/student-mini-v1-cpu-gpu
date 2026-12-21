#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== verify_all MANIFEST 预期 ==="
grep -n 'eq 7\|eq 6\|MANIFEST\|有意改过' verify_all.sh | head -8
echo "=== 报告里 GPU 未做/进行中的表述 ==="
grep -n 'GPU.*未做\|GPU.*未流水\|GPU.*未完成\|D\.2 只有\|D\.2 目前\|进行中' cpu/REPORT.md | head -12
