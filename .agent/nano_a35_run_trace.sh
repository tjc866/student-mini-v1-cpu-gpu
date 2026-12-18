#!/usr/bin/env bash
# A3.5: run the patched (trace-dumping) NanoChat RTL simulation of one session,
# wait for STUDENT_NATIVE_CPU_COMPLETE, then stop it -> <gateware>/soc_trace.txt
set -u
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
W="$ROOT/sources/build/student-mini/native-cpu/679de991edd2ae265faea71960dd9d2e6db30c855be7363fa19f84d803999998/soc/gateware"
IMG="$ROOT/sources/build/student-mini/selected-native-image/0a7fb585f83b22a93e9bb9aa61b5583d1c0b2c44d82b9638aefc7a4af7838175/"
LOG="$ROOT/gate/logs/nano-rtl-trace.log"
cd "$W" || exit 1
export COURSE_ROOT="$ROOT" COURSE_NATIVE_IMAGE_DIR="$IMG" \
       COURSE_VERILATOR_BIN="$HOME/tools/verilator-5.040/bin/verilator" \
       MAKEFLAGS="-j2" PYTHONUNBUFFERED="1" CUDA_VISIBLE_DEVICES="" HIP_VISIBLE_DEVICES=""
unset COURSE_STUDENT_MINI
rm -f soc_trace.txt "$LOG"
"$W/obj_dir/Vsim" > "$LOG" 2>&1 &
PID=$!
for i in $(seq 1 600); do
  if grep -q 'STUDENT_NATIVE_CPU_COMPLETE' "$LOG" 2>/dev/null; then break; fi
  if ! kill -0 "$PID" 2>/dev/null; then break; fi
  sleep 1
done
sleep 3
kill -TERM "$PID" 2>/dev/null
sleep 1
kill -KILL "$PID" 2>/dev/null
echo "done: $(grep -c . "$LOG") log lines"
tail -3 "$LOG"
ls -la "$W/soc_trace.txt" 2>/dev/null | cut -c1-90
cp "$W/soc_trace.txt" "$ROOT/gate/soc/soc_trace_nano_raw.txt" 2>/dev/null
