#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
P=.agent/logs/progress3.txt
LOG=/tmp/openroad-main3.log
B=sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/src/openroad
echo "===== 监控3 开始 $(date '+%F %T') =====" >> "$P"
for i in $(seq 1 150); do
  pct=$(grep -o '\[ *[0-9]*%\]' "$LOG" 2>/dev/null | tail -1)
  echo "$(date '+%T') $pct" >> "$P"
  if [ -f "$B" ]; then echo "$(date '+%T') BUILT $(ls -l "$B" | awk '{print $5}')" >> "$P"; break; fi
  if ! pgrep -f "make -j4 openroad" >/dev/null 2>&1; then
    echo "$(date '+%T') 退出: $(tail -2 "$LOG" 2>/dev/null | tr '\n' ' ')" >> "$P"; break
  fi
  sleep 60
done
