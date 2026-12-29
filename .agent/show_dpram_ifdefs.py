# -*- coding: utf-8 -*-
p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/rtl/libs/VX_dp_ram.sv'
for i, l in enumerate(open(p), 1):
    s = l.strip()
    if s.startswith('`ifdef') or s.startswith('`ifndef') or s.startswith('`else') or s.startswith('`endif') or s.startswith('`elsif'):
        print(i, s[:60])
