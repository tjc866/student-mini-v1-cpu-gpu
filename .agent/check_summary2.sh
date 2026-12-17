#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
python3 - <<'EOF'
import json
d = json.load(open('gate/work/program-soc-orig2/summary.json'))
print('nets', d['nets'], 'elements', d['elements'], 'flops', d['flops'], 'macros', d['macros'], 'undriven', d['undriven_nets'])
EOF
echo "pc bits now:"; grep -c 'fetchPc_pc\[' gate/work/program-soc-orig2/names.txt
grep -E 'fetchPc_pc\[|iBusWishbone_ADR\[' gate/work/program-soc-orig2/names.txt | head -6 | cut -c1-80
