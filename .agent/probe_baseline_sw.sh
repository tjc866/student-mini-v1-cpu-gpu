#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
GW=sources/build/student-mini/cpu/first-case-ok/soc
echo "=== software dir ==="
ls "$GW/software" | head -20
ls "$GW/software/include" 2>/dev/null | head -20
echo "=== sim_rom.init size / firmware ==="
ls -l "$GW/gateware/sim_rom.init"
echo "=== look for 1000 / question / test in software ==="
find "$GW/software" -maxdepth 2 -type f | head -20
echo "=== the 5fc8cb45 sim.v exists? ==="
ls sources/build/student-mini/cpu/5fc8cb45bf506fcd3f292cbe60e8e6658e0e6b69c34180627b4eb946b08a7838/soc/gateware/sim.v 2>/dev/null || echo NO
echo "=== diff first-case-ok vs f6e2969 sim.v size ==="
ls -l "$GW/gateware/sim.v" sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/soc/gateware/sim.v
