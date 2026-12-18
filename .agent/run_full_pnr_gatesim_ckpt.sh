#!/usr/bin/env bash
# Whole-chip gatesim on the pre-optimization P&R netlist (110M-edge port trace),
# with checkpoint/resume (-O3 native build, patched gatesim2).  Runs in a loop so
# a killed process resumes from out-full-pnr/ckpt.bin; stops once gatesim.json
# exists.  Started by the user systemd unit gatesim-full.service.
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT/gate" || exit 1
mkdir -p out-full-pnr logs
while true; do
  if [ -f out-full-pnr/gatesim.json ]; then break; fi
  if pgrep -f 'gatesim2 .*program-soc-pnr/program.txt .*soc_trace\.txt' >/dev/null; then
    sleep 30; continue
  fi
  ./work/gatesim2 work/program-soc-pnr/program.txt work/program-soc-pnr/saifmap.txt \
    soc/soc_trace.txt out-full-pnr --mismatch-log 20 \
    --ckpt out-full-pnr/ckpt.bin --ckpt-every 500000 >> logs/gatesim-full-pnr.log 2>&1
  rc=$?
  if [ -f out-full-pnr/gatesim.json ]; then break; fi
  echo "run exited rc=$rc at $(date '+%T'), will resume from checkpoint" >> logs/gatesim-full-pnr.log
  sleep 5
done
echo "DONE $(date '+%T')" >> logs/gatesim-full-pnr.log
