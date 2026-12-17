#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
awk '{print $1}' /tmp/ibusids.txt | grep -v 'ibus_adr\[' | head -25
