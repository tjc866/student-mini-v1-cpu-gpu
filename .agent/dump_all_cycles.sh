#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
g++ -O3 -std=c++17 -o gate/work/gatesim3 sources/tools/gatesim/gatesim.cpp || exit 1
FILE="${1:-/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/vortex_trace0_short.txt}"
FROM="${2:-0}"; TO="${3:-2}"
cd "$ROOT/gate" || exit 1
for tag in routed pre; do
  if [ "$tag" = "routed" ]; then prog=work/program-vortex; else prog=work/program-vortex-pre; fi
  mkdir -p out-all-$tag; rm -f out-all-$tag/*
  GS_DUMP_FROM=$FROM GS_DUMP_TO=$TO GS_DUMP_NETS=ALL \
    ./work/gatesim3 $prog/program.txt $prog/saifmap.txt "$FILE" out-all-$tag --check-from 100000 \
    > "$ROOT/gate/logs/vortex-dumpall-$tag.log" 2>&1
  echo "$tag rc=$?"
done
