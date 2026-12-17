#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/soc_baseline_synth_clean.v
P=gate/pnr/unit_full.v
for n in one_ zero_ _000610_ _000621_ _000622_; do
  echo "== $n"
  echo -n "synth: "; grep -c "\b$n\b" "$S"
  grep "\b$n\b" "$S" | head -3
  echo -n "pnr: "; grep -c "\b$n\b" "$P"
  grep "\b$n\b" "$P" | head -3
done
