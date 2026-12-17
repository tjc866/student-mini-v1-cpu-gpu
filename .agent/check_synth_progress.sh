#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
L=gate/logs/soc-baseline-synth.log
a=$(stat -c %s "$L")
sleep 20
b=$(stat -c %s "$L")
echo "log size: $a -> $b"
pid=$(pgrep -f 'yosys /tmp/soc_base' | head -1)
echo "yosys pid: $pid"
if [ -n "$pid" ]; then ps -o etime=,time=,rss= -p "$pid"; fi
tail -2 "$L" | cut -c1-110
