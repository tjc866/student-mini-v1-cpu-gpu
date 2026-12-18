import re, sys
from pathlib import Path

B = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/student-mini/native-cpu/679de991edd2ae265faea71960dd9d2e6db30c855be7363fa19f84d803999998/soc/gateware')
p = B / 'sim_init.cpp'
t = p.read_text()

if 'Vsim___024root.h' not in t:
    t = t.replace('#include "Vsim.h"', '#include "Vsim.h"\n#include "Vsim_sim.h"\n#include "Vsim___024root.h"', 1)

dump = r'''static Vsim *g_trace_sim = nullptr;
static long g_edge_count = 0;
static int g_prev_clk = -1;
static unsigned long long g_last_lo = 0, g_last_hi = 0;
static unsigned g_last_out = 0;
static bool g_trace_init = false;
static FILE *g_trace_fp = nullptr;

extern "C" void litex_sim_dump()
{
    if (!g_trace_sim) return;
    Vsim___024root *r = g_trace_sim->rootp;
    Vsim_sim *s = r->sim;
    if (!g_trace_init) {
        g_trace_init = true;
        g_trace_fp = fopen("soc_trace.txt", "w");
        if (g_trace_fp) {
            fprintf(g_trace_fp, "L C sys_clk 1\n");
            fprintf(g_trace_fp, "L I build_soc_coursesimsoc_dfi_p0_rddata 128\n");
            fprintf(g_trace_fp, "L I build_soc_coursesimsoc_dfi_p0_rddata_valid 1\n");
            fprintf(g_trace_fp, "L I serial_sink_data 8\n");
            fprintf(g_trace_fp, "L I serial_sink_valid 1\n");
            fprintf(g_trace_fp, "L I serial_source_ready 1\n");
            fprintf(g_trace_fp, "L O serial_source_data 8\n");
            fprintf(g_trace_fp, "L O serial_source_valid 1\n");
            fprintf(g_trace_fp, "L O serial_sink_ready 1\n");
            fprintf(g_trace_fp, "L O sim_trace 1\n");
        }
    }
    int clk = (int)(r->sys_clk & 1);
    if (g_prev_clk >= 0 && clk && !g_prev_clk) ++g_edge_count;
    g_prev_clk = clk;
    if (clk != 0) return;   /* record only in the low phase (before the next rising edge) */

    unsigned r0 = (unsigned)s->__PVT__build_soc_coursesimsoc_new_banks_read_data3[0];
    unsigned r1 = (unsigned)s->__PVT__build_soc_coursesimsoc_new_banks_read_data3[1];
    unsigned r2 = (unsigned)s->__PVT__build_soc_coursesimsoc_new_banks_read_data3[2];
    unsigned r3 = (unsigned)s->__PVT__build_soc_coursesimsoc_new_banks_read_data3[3];
    unsigned valid = (unsigned)s->__PVT__build_soc_coursesimsoc_new_banks_read3 & 1;
    unsigned sink_data = (unsigned)r->serial_sink_data & 0xff;
    unsigned sink_valid = (unsigned)r->serial_sink_valid & 1;
    unsigned src_ready = (unsigned)r->serial_source_ready & 1;

    unsigned w0 = (r0 << 11) | (valid << 10) | (sink_data << 2) | (sink_valid << 1) | src_ready;
    unsigned w1 = (r1 << 11) | (r0 >> 21);
    unsigned w2 = (r2 << 11) | (r1 >> 21);
    unsigned w3 = (r3 << 11) | (r2 >> 21);
    unsigned w4 = (r3 >> 21);
    unsigned long long lo = ((unsigned long long)w1 << 32) | w0;
    unsigned long long hi = ((unsigned long long)w3 << 32) | w2;

    if (g_edge_count == 0 || lo != g_last_lo || hi != g_last_hi) {
        if (g_trace_fp) {
            if (w4) fprintf(g_trace_fp, "I %ld %x%08x%08x%08x%08x\n", g_edge_count, w4, w3, w2, w1, w0);
            else    fprintf(g_trace_fp, "I %ld %08x%08x%08x%08x\n", g_edge_count, w3, w2, w1, w0);
        }
        g_last_lo = lo; g_last_hi = hi;
    }

    unsigned out = (((unsigned)r->serial_source_data & 0xff) << 3) |
                   (((unsigned)r->serial_source_valid & 1) << 2) |
                   (((unsigned)r->serial_sink_ready & 1) << 1) |
                   ((unsigned)r->sim_trace & 1);
    if (g_edge_count == 0 || out != g_last_out) {
        if (g_trace_fp) fprintf(g_trace_fp, "O %ld %x\n", g_edge_count, out);
        g_last_out = out;
    }
    if ((g_edge_count % 10000000) == 0 && g_trace_fp && g_edge_count > 0) {
        fflush(g_trace_fp);
        fprintf(stderr, "TRACE edges=%ld\n", g_edge_count);
    }
}
'''

pat = re.compile(r'extern "C" void litex_sim_dump\(\)\s*\{.*?\n\}', re.S)
if pat.search(t):
    t = pat.sub(lambda m: dump, t, count=1)
else:
    raise SystemExit('litex_sim_dump not found')

if 'g_trace_sim = sim;' not in t:
    t = t.replace('    *out=sim;', '    g_trace_sim = sim;\n    *out=sim;', 1)
p.write_text(t)
print('patched', p)
