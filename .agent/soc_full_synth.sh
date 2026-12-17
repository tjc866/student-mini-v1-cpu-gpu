#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
LIB=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
echo "lib: $LIB"
sed '$d' "$ROOT/gate/soc/memmap_cut.ys" > /tmp/soc_synth_head.ys
cat >> /tmp/soc_synth_head.ys <<EOF
techmap
opt
dfflibmap -liberty $LIB
abc -liberty $LIB -fast
opt_clean
stat
write_verilog -noattr $ROOT/gate/soc/soc_baseline_synth.v
EOF
cd "$ROOT/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware" || exit 1
timeout -k 10 3600 yosys /tmp/soc_synth_head.ys > "$ROOT/gate/logs/soc-synth-full.log" 2>&1
echo "yosys rc=$?"
grep -aE 'Number of cells' "$ROOT/gate/logs/soc-synth-full.log" | tail -1
grep -a 'vortex_sp_32x1024_w4' "$ROOT/gate/logs/soc-synth-full.log" | tail -1
ls -l "$ROOT/gate/soc/soc_baseline_synth.v" 2>/dev/null
grep -c 'sky130_fd_sc_hd' "$ROOT/gate/soc/soc_baseline_synth.v" 2>/dev/null
