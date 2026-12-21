#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
find . -name 'gatesim*.cpp' -not -path './.git/*' | head -5
find . -name 'gatesim.cpp' -not -path './.git/*' | head -5
ls gate/work | head -10
