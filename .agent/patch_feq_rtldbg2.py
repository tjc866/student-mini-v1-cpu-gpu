import re
from pathlib import Path
B = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware')
p = B / 'sim_init.cpp'
t = p.read_text()
old = '''    if (g_edge_count >= 4158 && g_edge_count <= 4166) {
        Vsim_VexRiscv *v = r->sim->VexRiscv;
        fprintf(stderr, "RTLDBG %ld pc=%08x dc_rsp=%08x dc_symr=%08x sym0r=%08x wr=%d\\n",
            g_edge_count,
            (unsigned)(v->__PVT__IBusCachedPlugin_fetchPc_pc),
            (unsigned)(v->__PVT__dataCache_1__DOT___zz_ways_0_dataReadRspMem),
            (unsigned)(v->__PVT__dataCache_1__DOT___zz_ways_0_datasymbol_read),
            (unsigned)(v->__PVT__dataCache_1__DOT___zz_ways_0_datasymbol_read_1),
            (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_wrport_adr & 15));
    }
'''
new = '''    if ((g_edge_count <= 8) || (g_edge_count >= 4158 && g_edge_count <= 4166)) {
        Vsim_VexRiscv *v = r->sim->VexRiscv;
        fprintf(stderr, "RTLDBG %ld pc=%08x booted=%d inc=%d dc_rsp=%08x wr=%d\\n",
            g_edge_count,
            (unsigned)(v->__PVT__IBusCachedPlugin_fetchPc_pc),
            (int)(v->__PVT__IBusCachedPlugin_fetchPc_booted & 1),
            (int)(v->__PVT__IBusCachedPlugin_fetchPc_inc & 1),
            (unsigned)(v->__PVT__dataCache_1__DOT___zz_ways_0_dataReadRspMem),
            (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_wrport_adr & 15));
    }
'''
if old in t:
    t = t.replace(old, new, 1)
    p.write_text(t)
    print('rtldbg extended')
else:
    print('old block not found')
