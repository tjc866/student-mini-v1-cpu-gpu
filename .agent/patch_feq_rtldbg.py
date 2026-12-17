import re
from pathlib import Path

B = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware')
p = B / 'sim_init.cpp'
t = p.read_text()

if 'RTLDBG' in t:
    print('already has RTLDBG'); raise SystemExit
if 'Vsim_VexRiscv.h' not in t:
    t = t.replace('#include "Vsim_sim.h"', '#include "Vsim_sim.h"\n#include "Vsim_VexRiscv.h"', 1)

marker = '    if ((g_edge_count % 10000000) == 0 && g_trace_fp && g_edge_count > 0) {'
dbg = r'''    if (g_edge_count >= 4158 && g_edge_count <= 4166) {
        Vsim_VexRiscv *v = r->sim->VexRiscv;
        fprintf(stderr, "RTLDBG %ld pc=%08x dc_rsp=%08x dc_symr=%08x sym0r=%08x wr=%d\n",
            g_edge_count,
            (unsigned)(v->__PVT__IBusCachedPlugin_fetchPc_pc),
            (unsigned)(v->__PVT__dataCache_1__DOT___zz_ways_0_dataReadRspMem),
            (unsigned)(v->__PVT__dataCache_1__DOT___zz_ways_0_datasymbol_read),
            (unsigned)(v->__PVT__dataCache_1__DOT___zz_ways_0_datasymbol_read_1),
            (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_wrport_adr & 15));
    }
'''
if marker in t:
    t = t.replace(marker, dbg + marker, 1)
    p.write_text(t)
    print('RTLDBG inserted')
else:
    print('marker missing')
