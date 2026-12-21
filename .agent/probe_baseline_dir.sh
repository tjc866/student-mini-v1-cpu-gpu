#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
for d in fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c 0304ff3344f65577f4c5fc8aaef6d99b7b15108a1652fb2a173bc93084f4a33e 376ee3c1390d929fda11b66da6ec3b740cbe0fb74fabc83bd2d6effe8aee4912 958aadf58a7e94b9d8a981b1c9f4fe7dad41a5b6b6f96ec58c7dae0a69902be7; do
  f=sources/build/student-mini/cpu/$d/soc/gateware/sim.v
  [ -f "$f" ] && md5sum "$f"
done
echo "--- first-case-ok ---"
md5sum sources/build/student-mini/cpu/first-case-ok/soc/gateware/sim.v
echo "--- fe398d obj_dir ---"
ls sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware/obj_dir 2>/dev/null | head -6
echo "--- fe398d console ---"
ls -l sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/console.log 2>/dev/null
