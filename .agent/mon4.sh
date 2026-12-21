#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
P=.agent/logs/progress4.txt
LOG=/tmp/openroad-main4.log
B=sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/src/openroad
echo "===== 监控4 开始 $(date '+%F %T') =====" >> "$P"
for i in $(seq 1 240); do
  pct=$(grep -o '\[ *[0-9]*%\]' "$LOG" 2>/dev/null | tail -1)
  echo "$(date '+%T') $pct" >> "$P"
  if [ -x "$B" ]; then echo "$(date '+%T') BUILT" >> "$P"; exit 0; fi
  if ! pgrep -f "make -j6 openroad" >/dev/null 2>&1; then
    echo "$(date '+%T') 退出: $(tail -2 "$LOG" 2>/dev/null | tr '\n' ' ')" >> "$P"; exit 1
  fi
  sleep 60
done
