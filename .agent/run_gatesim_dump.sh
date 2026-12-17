#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
python3 .agent/extract_dump_pins.py | tail -8
IDX=$(awk '{print $3}' gate/soc/dump_pins.txt | paste -sd, -)
echo "idx count: $(echo "$IDX" | tr ',' '\n' | wc -l)"
cd "$ROOT/gate" || exit 1
rm -rf out-soc20k3 && mkdir -p out-soc20k3
GS_DUMP_CYCLE=4162 GS_DUMP_NETS="$IDX" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc2/program.txt" \
  "$ROOT/gate/work/program-soc2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-soc20k3 2>&1 | grep -a 'DUMP 4162' | head -1 | cut -c1-400
