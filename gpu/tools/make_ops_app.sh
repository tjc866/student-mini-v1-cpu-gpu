#!/usr/bin/env bash
# 把课程包的算子源码搬进 Vortex 的测试目录，供 GPU kernel 使用。
#
# 修正点：
#   1. include 路径从 "include/xxx.h" 改成本地 "xxx.h"
#   2. 去掉 student_mini_scalar.c 里的 COURSE_W8A8_MMIO 块（GPU 没有 MMIO）
#
# 用法：bash gpu/tools/make_ops_app.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SRC="$ROOT/sources/software"
DST="$ROOT/sources/third_party/src/vortex/tests/regression/w8a8ops"

mkdir -p "$DST"

cp "$SRC/operator_scalar.c"             "$DST/operator_scalar.c"
cp "$SRC/include/operator_scalar.h"     "$DST/operator_scalar.h"
cp "$SRC/include/numeric_luts.h"        "$DST/numeric_luts.h"
cp "$SRC/include/student_mini_scalar.h" "$DST/student_mini_scalar.h"
cp "$SRC/student_mini_scalar.c"         "$DST/student_mini_scalar.c"

# include 路径本地化
for f in "$DST/operator_scalar.c" "$DST/student_mini_scalar.c"; do
    sed -i \
        -e 's|#include "include/operator_scalar.h"|#include "operator_scalar.h"|' \
        -e 's|#include "include/numeric_luts.h"|#include "numeric_luts.h"|' \
        -e 's|#include "include/student_mini_scalar.h"|#include "student_mini_scalar.h"|' \
        "$f"
done

# 去掉 MMIO 块
python3 - "$DST/student_mini_scalar.c" <<'PY'
import sys
from pathlib import Path
p = Path(sys.argv[1])
t = p.read_text(encoding="utf-8")
s = t.find("#ifdef COURSE_W8A8_MMIO")
if s >= 0:
    e = t.find("#endif", s)
    e = t.index("\n", e) + 1
    p.write_text(t[:s] + t[e:], encoding="utf-8")
    print("已去掉 MMIO 块")
else:
    print("没有 MMIO 块")
PY

echo "包含文件:"
grep -h '^#include' "$DST/operator_scalar.c" "$DST/student_mini_scalar.c" | sort -u
echo "完成：$DST"
