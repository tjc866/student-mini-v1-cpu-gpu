#!/usr/bin/env bash
echo "=== cmdline of init-watcher ==="
for p in $(pgrep -f init-watcher); do
  echo "pid=$p"
  tr '\0' ' ' < /proc/$p/cmdline; echo
  readlink /proc/$p/cwd
  ls -l /proc/$p/fd 2>/dev/null | head -5
done
echo "=== agent_run processes ==="
pgrep -af agent_run.sh
echo "=== watcher log ==="
tail -3 /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/watcher.log
