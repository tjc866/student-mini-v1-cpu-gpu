# -*- coding: utf-8 -*-
# Run the open-question images (q1..q11; q0 is run separately) on the CPU NanoChat RTL harness
# and record the generated tokens per question.
import json, os, re, subprocess, sys
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
env = os.environ.copy()
env['PATH'] = (ROOT + '/sources/.venv/bin:' + os.path.expanduser('~/tools/riscv32-gnu-toolchain/bin')
               + ':' + os.path.expanduser('~/tools/llvm-vortex/bin') + ':' + env['PATH'])
start = int(sys.argv[1]) if len(sys.argv) > 1 else 1
out = open(ROOT + '/gate/logs/cpu-nano-open-questions.txt', 'a')
for i in range(start, 12):
    d = ROOT + '/gate/logs/nano-q/q%d' % i
    logpath = ROOT + '/gate/logs/cpu-nano-q%d.log' % i
    with open(logpath, 'w') as lg:
        p = subprocess.run([ROOT + '/sources/.venv/bin/python3',
                            ROOT + '/sources/scripts/run_student_mini_native_cpu.py',
                            '--image-dir', d], cwd=ROOT, env=env, stdout=lg, stderr=subprocess.STDOUT)
    lines = open(logpath).read().splitlines()
    work = None
    for ln in lines[:3]:
        try:
            work = json.loads(ln).get('work')
        except Exception:
            pass
    toks = []
    q = ''
    if work:
        try:
            q = open(ROOT + '/gate/logs/nano-q/q%d/question.txt' % i).read().strip()
        except Exception:
            pass
        try:
            c = open(work + '/console.log', errors='ignore').read()
            toks = [(int(a), int(b)) for a, b in re.findall(r'STUDENT_NATIVE_TOKEN step=(\d+) token=(\d+)', c)]
            done = 'STUDENT_NATIVE_CPU_COMPLETE' in c
        except Exception:
            done = False
    else:
        done = False
    out.write('== q%d %s == rc=%d complete=%s tokens=%s\n' % (i, q, p.returncode, done, ' '.join(str(b) for _, b in toks)))
    out.flush()
    print(i, q, [b for _, b in toks], done, work)
out.close()
