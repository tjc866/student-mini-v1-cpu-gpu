#!/usr/bin/env bash
ps -eo pid,etime,pcpu,pmem,rss,args | grep -E 'gatesim3' | grep -v grep | head -5 | cut -c1-160
echo ---
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
ls -la gate/out-syn-pre/ 2>/dev/null | head -8
ls -la gate/out-syn-routed/ 2>/dev/null | head -8
wc -c gate/logs/gatesim-syn-pre.log 2>/dev/null
