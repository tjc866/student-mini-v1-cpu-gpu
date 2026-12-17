#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
nohup setsid bash .agent/soc_full_synth_orig.sh > gate/logs/soc-synth-orig-run.log 2>&1 < /dev/null &
sleep 2
echo started
