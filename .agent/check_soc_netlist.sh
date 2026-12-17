#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "print cells:"; grep -c 'print' gate/soc/soc_baseline_synth.v || true
echo "check cells:"; grep -c '\$check' gate/soc/soc_baseline_synth.v || true
echo "module count:"; grep -c '^module ' gate/soc/soc_baseline_synth.v || true
echo "module names:"; grep '^module ' gate/soc/soc_baseline_synth.v | head -5
echo "top ports line:"; grep -o 'module sim([^;]*' gate/soc/soc_baseline_synth.v | head -c 400; echo
