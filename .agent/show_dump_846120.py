# -*- coding: utf-8 -*-
l = [x for x in open('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/gatesim_dump_c0_0.log') if x.startswith('DUMP 0 ')][0]
i = l.find('846120=')
print(repr(l[i-120:i+200]))
