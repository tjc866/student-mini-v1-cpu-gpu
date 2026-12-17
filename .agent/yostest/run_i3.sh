#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/yostest || exit 1
yosys i3.ys > /tmp/i3.log 2>&1
echo "exit: $?"
grep -a -n 'attribute' /tmp/i3.log | head -10
echo "=== around first wire r ==="
grep -a -A4 'wire .r' /tmp/i3.log | head -10
echo "=== tail ==="
tail -20 /tmp/i3.log | cut -c1-120
