#!/usr/bin/env bash
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
nohup "$ROOT/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/bin/openroad" \
  -no_init -exit gate/pnr/nano14_fast.tcl > gate/logs/pnr-nano14.log 2>&1 &
echo "started pid $!"
