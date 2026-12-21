#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
A=sources/build/student-mini/cpu/first-case-ok/soc/gateware
B=sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware
for f in sim.v sim_rom.init sim_mem.init sim_sram.init; do
  echo "== $f"
  md5sum "$A/$f" 2>/dev/null
  md5sum "$B/$f" 2>/dev/null
done
echo "=== diff sim.v (lines) ==="
diff <(cat "$A/sim.v") <(cat "$B/sim.v") | head -20
echo "=== rom md5 ==="
