#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
stat -c '%s %y' gate/logs/pnr-full-raw.log
echo "openroad processes:"
pgrep -af 'openroad -no_init' | head -3
pid=$(pgrep -f 'openroad -no_init' | head -1)
echo "pid=$pid"
if [ -n "$pid" ]; then ps -o etime=,time=,rss=,stat= -p "$pid"; fi
free -m | head -2
tail -1 gate/logs/pnr-full-raw.log | cut -c1-100
