#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
S=gate/soc/soc_baseline_synth_clean.v
P=gate/pnr/unit_full.v
echo "synth 1'h1: $(grep -c "1'h1" "$S")"
echo "synth 1'h0: $(grep -c "1'h0" "$S")"
echo "pnr 1'h1: $(grep -c "1'h1" "$P")"
echo "pnr assign: $(grep -c 'assign' "$P")"
echo "--- synth assigns ---"
grep 'assign' "$S" | head -5
echo "--- pnr assigns ---"
grep 'assign' "$P" | head -5
echo "--- synth sim_trace ---"
grep -n 'sim_trace' "$S" | head -3
echo "--- pnr sim_trace ---"
grep -n 'sim_trace' "$P" | head -3
