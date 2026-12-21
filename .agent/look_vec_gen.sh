#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
ls cpu/vectors | head
echo "=== 找生成 tb_vec.hex 的脚本 ==="
grep -rln "tb_vec" --include=*.py --include=*.sh --include=*.md . 2>/dev/null | head -10
echo "=== tb_vec_mmio.cpp 的字段 ==="
head -60 gate/tb_vec_mmio.cpp | grep -nE "fields|op|lo|hi|scale|want|fscanf|sscanf" | head -20
