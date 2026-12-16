// 4741 条向量 → MMIO 协议 → RTL dump（每周期输入/输出），用于 gatesim 与网表比对。
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include "Vw8a8_mmio.h"
#include "Vw8a8_mmio___024root.h"

int main(int argc, char** argv) {
    const char* vecfile = argc > 1 ? argv[1] : "tb_vec.hex";
    const char* out = argc > 2 ? argv[2] : "vecmmio_dump.txt";
    FILE* fv = fopen(vecfile, "r");
    FILE* fp = fopen(out, "w");
    if (!fv || !fp) { fprintf(stderr, "open fail\n"); return 1; }
    Vw8a8_mmio top;
    top.clk_i = 0; top.rst_ni = 0; top.cyc_i = 0; top.stb_i = 0; top.sel_i = 0;
    top.we_i = 0; top.adr_i = 0; top.dat_i = 0;
    auto tick = [&]() { top.clk_i = 0; top.eval(); top.clk_i = 1; top.eval(); };
    long cycle = 0;
    for (int i = 0; i < 5; i++) { tick(); cycle++; }
    top.rst_ni = 1;
    auto dump = [&]() {
        if (cycle >= 7300 && cycle <= 7310) {
            unsigned v = (unsigned)(top.rootp->w8a8_mmio__DOT__u_q511__DOT__sh_q[0]) & 0x1ff;
            unsigned s = (unsigned)(top.rootp->w8a8_mmio__DOT__u_q511__DOT__shift_s0) & 0x1ff;
            fprintf(stderr, "RTLDBG cycle=%ld sh_q0=0x%x shift_s0=0x%x\n", cycle, v, s);
        }
        fprintf(fp, "%ld %d %d %d %d %d %u %u %u %u\n", cycle,
            (int)top.rst_ni, (int)top.cyc_i, (int)top.stb_i, (int)top.sel_i,
            (int)top.we_i, (unsigned)top.adr_i, (unsigned)top.dat_i,
            (unsigned)top.dat_o, (unsigned)top.ack_o);
    };
    uint32_t read_val = 0;
    auto transact = [&](uint32_t addr, int we, uint32_t dat) {
        top.cyc_i = 1; top.stb_i = 1; top.sel_i = 1; top.we_i = we;
        top.adr_i = addr; top.dat_i = dat;
        dump(); tick(); cycle++;
        for (int w = 0; w < 40; w++) {
            dump(); tick(); cycle++;
            if (top.ack_o) { read_val = (uint32_t)top.dat_o; break; }
        }
        top.cyc_i = 0; top.stb_i = 0; top.sel_i = 0; top.we_i = 0;
        dump(); tick(); cycle++;
        dump(); tick(); cycle++;
    };
    char line[256];
    int n = 0, checked = 0, bad = 0;
    while (fgets(line, sizeof line, fv)) {
        if (line[0] == '#' || line[0] == '\n') continue;
        // 32 hex chars: value[0:15] scale[16:23] op[24] st[25] want[26:31]
        if (strlen(line) < 32) continue;
        char vb[17], sb[9], ob[3], wb[7];
        memcpy(vb, line, 16); vb[16] = 0;
        memcpy(sb, line+16, 8); sb[8] = 0;
        memcpy(ob, line+24, 2); ob[2] = 0;
        memcpy(wb, line+26, 6); wb[6] = 0;
        uint64_t value = strtoull(vb, 0, 16);
        uint32_t scale = (uint32_t)strtoul(sb, 0, 16);
        int op = (int)strtol(ob, 0, 16);
        int st = (int)(strtol(ob, 0, 16) >> 4) & 0xf;  // 高 4 位是 st？按 tb 格式 op[31:28] st[27:24]
        // 实际 tb 格式: op 4 bit 在 [31:28], st 在 [27:24] → 两个 hex 字符: 第一个是 op, 第二个是 st
        int op2 = (int)(strtol(ob, 0, 16) >> 4) & 0xf;
        int st2 = (int)(strtol(ob, 0, 16)) & 0xf;
        uint32_t want = (uint32_t)strtoul(wb, 0, 16);
        (void)st;
        transact(0, 1, (uint32_t)op2);
        transact(1, 1, (uint32_t)(value & 0xffffffffu));
        transact(2, 1, (uint32_t)(value >> 32));
        transact(3, 1, scale);
        transact(5, 0, 0);
        // 期望的读回值
        uint32_t expect = 0;
        if (st2 == 0) {
            if (op2 == 0) { int16_t q = (int16_t)(want & 0xffff); expect = (uint32_t)(int32_t)q; }
            else { int8_t r = (int8_t)(want & 0xff); expect = (uint32_t)(int32_t)r; }
        } else if (st2 == 0xe) { expect = 0x80000000u; }  // -2 → 0xE
        else if (st2 == 0xd) { expect = 0x80000001u; }    // -3 → 0xD
        checked++;
        if (read_val != expect) { if (bad < 5) fprintf(stderr, "vec %d op=%d st=%d got=%08x want=%08x\n", n, op2, st2, read_val, expect); bad++; }
        n++;
    }
    fclose(fv); fclose(fp);
    printf("vectors=%d checked=%d mismatches=%d cycles=%ld\n", n, checked, bad, cycle);
    return 0;
}
