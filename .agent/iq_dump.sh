#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
IDS="93319,22547,1635"
cd "$ROOT/gate" || exit 1
rm -rf out-iq && mkdir -p out-iq
GS_DUMP_FROM=136 GS_DUMP_TO=150 GS_DUMP_NETS="$IDS" timeout -k 10 600 \
  "$ROOT/gate/work/gatesim" "$ROOT/gate/work/program-soc-orig2/program.txt" \
  "$ROOT/gate/work/program-soc-orig2/saifmap.txt" "$ROOT/gate/soc/soc_trace_20k.txt" \
  out-iq 2>&1 | grep -a '^DUMP' | head -16
