#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
pid=$(pgrep -f 'openroad -no_init -exit full_route' | head -1)
echo "openroad pid=$pid"
for i in 1 2; do
  ps -o etime=,time=,rss=,stat= -p "$pid" 2>/dev/null
  sleep 15
done
stat -c '%s %y' gate/logs/pnr-full-raw.log
