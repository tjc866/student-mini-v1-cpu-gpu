#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
V=$ROOT/sources/third_party/src/vortex/hw/syn/yosys/build_Vortex
cd "$ROOT" || exit 1
cp "$V/reports/stat_lib.rpt" gate/logs/vortex-whole-syn-stat.txt
cp "$V/reports/sram_area.rpt" gate/logs/vortex-whole-syn-sram.txt
cp /tmp/vortex_syn.log gate/logs/vortex-whole-syn.log
cp "$V/out/Vortex.resolved.sdc" gate/logs/vortex-whole-syn.sdc 2>/dev/null
ls -la gate/logs/vortex-whole-syn* | cut -c40-
echo "latch warnings: $(grep -c 'Warning: Latch' gate/logs/vortex-whole-syn.log)"
