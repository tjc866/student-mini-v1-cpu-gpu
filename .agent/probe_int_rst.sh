#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== int_rst in synth netlist ==="
grep -n 'int_rst' gate/soc/soc_baseline_synth_clean.v | head -8 | cut -c1-140
echo "=== init attributes in netlist ==="
grep -c 'init =' gate/soc/soc_baseline_synth_clean.v
grep -n 'init =' gate/soc/soc_baseline_synth_clean.v | head -5 | cut -c1-120
echo "=== int_rst in gatesim names ==="
grep -n 'int_rst' gate/work/program-soc-orig/names.txt | head -5
echo "=== flop init in program (F lines) sample ==="
grep -c '^F ' gate/work/program-soc-orig/program.txt
grep '^F ' gate/work/program-soc-orig/program.txt | head -3
