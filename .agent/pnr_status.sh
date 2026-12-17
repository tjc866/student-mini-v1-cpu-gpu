#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
stat -c '%s %y' gate/logs/pnr-full-raw.log
pid=$(pgrep -f 'openroad -no_init -exit full_route' | tail -1)
echo "openroad pid=$pid"
ps -o etime=,time=,rss=,stat= -p "$pid" 2>/dev/null
tail -1 gate/logs/pnr-full-raw.log | cut -c1-110
date '+%T'
