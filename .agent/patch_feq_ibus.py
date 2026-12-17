import re
from pathlib import Path
B = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware')
p = B / 'sim_init.cpp'
t = p.read_text()
old_cond = 'if ((g_edge_count <= 8) || (g_edge_count % 100 == 0 && g_edge_count <= 4300) || (g_edge_count >= 4158 && g_edge_count <= 4166)) {'
new_cond = 'if ((g_edge_count >= 140 && g_edge_count <= 210) || (g_edge_count % 100 == 0 && g_edge_count <= 4300)) {'
t = t.replace(old_cond, new_cond, 1)
# add ibus fields to the print
old_fmt = 'fprintf(stderr, "RTLDBG %ld pc=%08x booted=%d inc=%d dc_rsp=%08x wr=%d\\n",'
new_fmt = 'fprintf(stderr, "RTLDBG %ld pc=%08x booted=%d inc=%d dc_rsp=%08x wr=%d ib_adr=%08x ib_stb=%d ib_cyc=%d ib_ack=%d ib_we=%d\\n",'
t = t.replace(old_fmt, new_fmt, 1)
old_args = '            (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_wrport_adr & 15));'
new_args = '''            (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_wrport_adr & 15),
            (unsigned)(v->__PVT__iBusWishbone_ADR),
            (int)(v->__PVT__iBusWishbone_STB & 1),
            (int)(v->__PVT__iBusWishbone_CYC & 1),
            (int)(v->__PVT__iBusWishbone_ACK & 1),
            (int)(v->__PVT__iBusWishbone_WE & 1));'''
t = t.replace(old_args, new_args, 1)
p.write_text(t)
print('ibus debug added')
