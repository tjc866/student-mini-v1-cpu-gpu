import re
from pathlib import Path

B = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware')
p = B / 'sim_init.cpp'
t = p.read_text()

# add debug print inside the trace function, just before the final closing brace of litex_sim_dump
marker = 'if ((g_edge_count % 10000000) == 0 && g_trace_fp && g_edge_count > 0) {'
dbg = r'''if (g_edge_count >= 4158 && g_edge_count <= 4166) {
        FILE *df = fopen("rtl_dbg.txt", "a");
        if (df) {
            Vsim_VexRiscv *v = r->sim->VexRiscv;
            fprintf(df, "DBG %ld wr_we=%d wr_adr=%d wr_dat=%d rd_re=%d rd_adr=%d rd_dat=%d lvl=%d dcrsp=%08x symr=%08x dcrsp2=%08x\n",
                g_edge_count,
                (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_wrport_we & 1),
                (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_wrport_adr & 15),
                (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_wrport_dat_w & 0xff),
                (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_rdport_re & 1),
                (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_rdport_adr & 15),
                (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_rdport_dat_r & 0x3ff),
                (int)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_level0 & 31),
                (unsigned)(v->__PVT__dataCache_1__DOT___zz_ways_0_dataReadRspMem),
                (unsigned)(v->__PVT__dataCache_1__DOT___zz_ways_0_datasymbol_read),
                (unsigned)(s->__PVT__build_soc_coursesimsoc_uart_tx_fifo_fifo_out_payload_data & 0xff));
            fclose(df);
        }
    }
    '''
if marker in t:
    t = t.replace(marker, dbg + marker, 1)
    # ensure the VexRiscv header is included and the VexRiscv member accessible
    p.write_text(t)
    print('debug inserted')
else:
    print('marker not found')
