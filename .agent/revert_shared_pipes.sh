#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
git checkout ecd7053 -- sources/shared/rtl/int32_scale_to_q5_11_pipe.sv sources/shared/rtl/q22_requantize_int8_pipe.sv sources/shared/rtl/w8a8_mmio.sv
git checkout -- gate/unit/w8a8_mmio_pipe5.v
echo "shared pipes/mmio reverted (CPU unchanged); CPU netlist restored from git"
grep -c 'en_i' sources/shared/rtl/int32_scale_to_q5_11_pipe.sv sources/shared/rtl/w8a8_mmio.sv 2>/dev/null
grep -c 'en_i' sources/third_party/src/vortex/hw/rtl/core/int32_scale_to_q5_11_pipe.sv sources/third_party/src/vortex/hw/rtl/core/w8a8_lane.sv 2>/dev/null
