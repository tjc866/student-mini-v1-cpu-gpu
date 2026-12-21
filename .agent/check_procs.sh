#!/usr/bin/env bash
echo "=== openroad / watchers ==="
ps -eo pid,ppid,pcpu,etime,cmd | grep -E 'openroad|agent_run|init-watcher' | grep -v grep | head -10
echo "=== pnr log ==="
ls -l /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/logs/pnr-pipe5-raw.log
date '+%T'
