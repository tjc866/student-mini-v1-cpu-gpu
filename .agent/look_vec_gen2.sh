#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== w8a8_vectors.txt ==="
wc -l cpu/vectors/w8a8_vectors.txt
head -5 cpu/vectors/w8a8_vectors.txt
echo "=== 谁生成 w8a8 向量 ==="
grep -rln "w8a8_vectors" --include=*.py --include=*.sh --include=*.md --include=*.c --include=*.cpp . 2>/dev/null | head -10
echo "=== 找向量生成器 ==="
ls cpu/tools 2>/dev/null | head; ls cpu/vectors
ls .agent/done | grep -i "vec" | head -10
