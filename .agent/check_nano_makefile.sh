#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex || exit 1
echo "--- source Makefile:"
grep -n 'COURSE_W8A8_INSTR' tests/regression/nano/Makefile
echo "--- build Makefile:"
ls -l build/tests/regression/nano/Makefile 2>/dev/null
readlink -f build/tests/regression/nano/Makefile 2>/dev/null
echo "--- build nano dir:"
ls build/tests/regression/nano/ 2>/dev/null | head -10
