#!/usr/bin/env bash
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
DST='/mnt/c/Users/田家臣/Desktop/yangcheng'
# updated docs
cp "$ROOT/交付说明.md" "$DST/交付说明.md"
cp "$ROOT/优化最终报告-技术交底书.md" "$DST/优化最终报告-技术交底书.md"
cp "$ROOT/cpu/REPORT.md" "$DST/REPORT-完整版.md"
cp "$ROOT/cpu/REPORT.md" "$DST/cpu/REPORT.md"
# new A3.5-GPU evidence
for f in gate/out-syn-pre/gatesim.json gate/out-syn-routed/gatesim.json \
         gate/logs/gatesim-syn-pre.log gate/logs/gatesim-syn-routed.log \
         gate/logs/gpu-nano-porttrace-syn.log \
         gate/models/vortex_ram_models.v; do
  mkdir -p "$DST/$(dirname $f)"
  cp "$ROOT/$f" "$DST/$f" 2>/dev/null && echo "copied $f" || echo "MISSING $f"
done
ls -la "$DST/gate/out-syn-routed/" | tail -3
