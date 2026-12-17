#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
P=gate/pnr/unit_full.v
for n in _000673_ _000672_ _068891_ _068915_; do
  echo "== $n: $(grep -c "\b$n\b" "$P")"
  grep -n "\b$n\b" "$P" | head -3 | cut -c1-120
done
echo "--- NC net usage sample ---"
grep -n '\b_NC1\b' "$P" | head -3
echo "--- how many cells reference _NC nets ---"
grep -c '_NC' "$P"
