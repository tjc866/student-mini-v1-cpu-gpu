// Verilator testbench for w8a8_mmio: drives random bus transactions and
// dumps per-cycle inputs/outputs for gatesim equivalence comparison.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include "Vw8a8_mmio.h"

static uint32_t lfsr = 0x12345678u;
static uint32_t rnd() { lfsr ^= lfsr << 13; lfsr ^= lfsr >> 17; lfsr ^= lfsr << 5; return lfsr; }

int main(int argc, char** argv) {
    int n_ops = argc > 1 ? atoi(argv[1]) : 200;
    const char* out = argc > 2 ? argv[2] : "rtl_dump.txt";
    FILE* fp = fopen(out, "w");
    Vw8a8_mmio top;
    // reset
    top.clk_i = 0; top.rst_ni = 0; top.cyc_i = 0; top.stb_i = 0; top.sel_i = 0;
    top.we_i = 0; top.adr_i = 0; top.dat_i = 0;
    auto eval = [&]() { top.clk_i = 0; top.eval(); top.clk_i = 1; top.eval(); };

    long cycle = 0;
    // -------- reset: hold rst_ni low for a few cycles --------
    for (int i = 0; i < 5; i++) { eval(); cycle++; }
    top.rst_ni = 1;

    auto dump = [&]() {
        fprintf(fp, "%ld %d %d %d %d %u %u %u %u %u\n", cycle,
            (int)top.rst_ni, (int)top.cyc_i, (int)top.stb_i, (int)top.sel_i,
            (int)top.we_i, (unsigned)top.adr_i, (unsigned)top.dat_i,
            (unsigned)top.dat_o, (unsigned)top.ack_o);
    };

    // -------- stimulus state machine --------
    int op_count = 0;
    // 用轮转模式：写 op/lo/hi/scale/go 各一次，然后读 result/status
    // 地址序列 0,1,2,3,4（写）然后 5,6（读）
    int seq = 0;
    uint32_t wr_vals[5];
    for (int i = 0; i < 5; i++) wr_vals[i] = rnd();

    while (op_count < n_ops) {
        int addr = seq % 7;
        int we = (addr < 5) ? 1 : 0;

        // 驱动：cyc/stb/sel=1，保持到 ack
        top.cyc_i = 1; top.stb_i = 1; top.sel_i = 1; top.we_i = we;
        top.adr_i = addr; top.dat_i = wr_vals[addr % 5];
        dump(); eval(); cycle++;
        // 等 ack（应该出现在下一拍）
        for (int w = 0; w < 8; w++) {
            dump(); eval(); cycle++;
            if (top.ack_o) break;
        }
        // 撤销请求
        top.cyc_i = 0; top.stb_i = 0; top.sel_i = 0; top.we_i = 0;
        dump(); eval(); cycle++;
        for (int i = 0; i < 2; i++) { dump(); eval(); cycle++; }

        seq++;
        if (addr == 5 || addr == 6) op_count++;
        if (seq % 7 == 0) for (int i = 0; i < 5; i++) wr_vals[i] = rnd();
    }
    fclose(fp);
    return 0;
}
