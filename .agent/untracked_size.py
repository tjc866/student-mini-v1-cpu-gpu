#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "== gate/logs big (>3MB):"
find gate/logs -maxdepth 1 -type f -size +3000k -printf '%s %p\n' | sort -nr | awk '{s+=$1} END {printf "  %d files, %.0f MB\n", NR, s/1048576}'
echo "== gate/out-* saif/ckpt/other untracked:"
find gate/out-* -maxdepth 1 -type f \( -name '*.saif' -o -name 'ckpt.bin' -o -name 'log1' -o -name 'log2' -o -name 'mismatch.log' \) -printf '%s\n' | awk '{s+=$1} END {printf "  %d files, %.0f MB\n", NR, s/1048576}'
echo "== gate/pnr big netlists:"
ls -la gate/pnr/*.v | awk '$5>10000000 {printf "  %.0f MB %s\n", $5/1048576, $9}'
echo "== cpu/evidence/w8a8-first-case: $(du -sm cpu/evidence/w8a8-first-case 2>/dev/null | cut -f1) MB"
echo "== cpu/q412_rtl/obj_dir: $(du -sm cpu/q412_rtl/obj_dir 2>/dev/null | cut -f1) MB"
echo "== gate/unit-tb: $(du -sm gate/unit-tb | cut -f1) MB"
echo "== gate/work: $(du -sm gate/work | cut -f1) MB"
echo "== sources/build: $(du -sm sources/build 2>/dev/null | cut -f1) MB"
echo "== sources/third_party: $(du -sm sources/third_party 2>/dev/null | cut -f1) MB"
echo "== .git size: $(du -sm .git | cut -f1) MB"
