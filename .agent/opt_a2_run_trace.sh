#!/usr/bin/env bash
# A2: record the port trace of the optimized 1000-question RTL run (build dc2ccfbd, w8a8)
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
W="$ROOT/sources/build/student-mini/cpu/dc2ccfbd694e98562aabb83a0c4323cd39ccef13b8c944ffea7f26862c3448fe/soc/gateware"
LOG="$ROOT/gate/logs/opt-rtl-trace.log"
cd "$W" || exit 1
export COURSE_ROOT="$ROOT" COURSE_STUDENT_MINI="1" \
       COURSE_VERILATOR_BIN="$HOME/tools/verilator-5.040/bin/verilator" \
       MAKEFLAGS="-j2" PYTHONUNBUFFERED="1"
rm -f soc_trace.txt "$LOG"
"$W/obj_dir/Vsim" > "$LOG" 2>&1 &
PID=$!
for i in $(seq 1 1800); do
  if grep -q 'STUDENT_CPU_COMPLETE' "$LOG" 2>/dev/null; then break; fi
  if ! kill -0 "$PID" 2>/dev/null; then break; fi
  sleep 1
done
sleep 6
kill -TERM "$PID" 2>/dev/null
sleep 1
kill -KILL "$PID" 2>/dev/null
echo "log lines: $(grep -c . "$LOG")"
tail -2 "$LOG" | cut -c1-160
cp "$W/soc_trace.txt" "$ROOT/gate/soc/soc_trace_opt_raw.txt"
ls -la "$ROOT/gate/soc/soc_trace_opt_raw.txt"
