#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== data 目录 ==="
ls data 2>/dev/null | head
ls data/golden 2>/dev/null | head
echo "=== vectors.jsonl 行数 ==="
wc -l data/golden/vectors.jsonl 2>/dev/null
head -2 data/golden/vectors.jsonl 2>/dev/null
echo "=== cpu/vectors/tb_vec.hex 行数 ==="
wc -l cpu/vectors/tb_vec.hex 2>/dev/null
head -3 cpu/vectors/tb_vec.hex 2>/dev/null
echo "=== 找 1000 题的数据 ==="
ls data | head -20
