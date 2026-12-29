#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
stat -c '%s %n' gate/logs/vortex-nano-porttrace-syn.txt gate/logs/vortex-nano-porttrace0.txt gate/logs/vortex-nano-trace-syn.txt
python3 - <<'PY'
p='/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/logs/vortex-nano-porttrace-syn.txt'
tot=0;n=0;mx=0
for l in open(p, errors='ignore'):
    n+=1; tot+=len(l); mx=max(mx,len(l))
print('lines',n,'avg',tot/n,'max',mx)
PY
