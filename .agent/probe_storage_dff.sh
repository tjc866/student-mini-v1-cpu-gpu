#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
L=gate/logs/soc-synth-full.log
echo "=== Mapping memory storage section ==="
awk '/Mapping memory .\\storage in module/{p=1} p{print NR": "$0} /Mapping memory .\\storage_1 in module/{if(p)exit}' "$L" | head -30 | cut -c1-160
echo "=== all read-port Check lines for storage ==="
grep -a "read port .\\\\storage'" "$L" | head -10 | cut -c1-150
