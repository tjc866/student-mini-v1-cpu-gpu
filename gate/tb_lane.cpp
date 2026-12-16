// Verilator testbench for w8a8_lane (GPU unit).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include "Vw8a8_lane.h"

static uint32_t lfsr = 0x9e3779b9u;
static uint32_t rnd() { lfsr ^= lfsr << 13; lfsr ^= lfsr >> 17; lfsr ^= lfsr << 5; return lfsr; }

int main(int argc, char** argv) {
    int n_ops = argc > 1 ? atoi(argv[1]) : 200;
    const char* out = argc > 2 ? argv[2] : "rtl_dump_gpu.txt";
    FILE* fp = fopen(out, "w");
    Vw8a8_lane top;
    top.clk_i = 0; top.rst_ni = 0; top.in_valid_i = 0; top.en_i = 1;
    top.in_op_i = 0; top.in_value_i = 0; top.in_scale_i = 0;
    auto tick = [&]() { top.clk_i = 0; top.eval(); top.clk_i = 1; top.eval(); };
    long cycle = 0;

    auto dump = [&]() {
        fprintf(fp, "%ld %d %d %u %llu %u %u %u %u\n", cycle,
            (int)top.rst_ni, (int)top.in_valid_i, (unsigned)top.in_op_i,
            (unsigned long long)top.in_value_i, (unsigned)top.in_scale_i,
            (unsigned)top.out_valid_o, (unsigned)top.out_result_o,
            (unsigned)top.out_status_o);
    };
    for (int i = 0; i < 5; i++) { dump(); tick(); cycle++; }
    top.rst_ni = 1;

    long done = 0;
    // warmup：填满流水线，让未复位寄存器被有效数据覆盖
    for (int wu = 0; wu < 8; wu++) {
        top.in_valid_i = 1; top.in_op_i = rnd() & 1u;
        top.in_value_i = ((uint64_t)rnd() << 32) | rnd();
        top.in_scale_i = rnd();
        dump(); tick(); cycle++;
    }
    top.in_valid_i = 0; dump(); tick(); cycle++;
    while (done < n_ops) {
        // 发一个请求
        top.in_valid_i = 1;
        top.in_op_i = rnd() & 1u;
        top.in_value_i = ((uint64_t)rnd() << 32) | rnd();
        top.in_scale_i = rnd();
        dump(); tick(); cycle++;
        top.in_valid_i = 0;
        dump(); tick(); cycle++;
        // 等 out_valid（最多 80 拍）
        for (int w = 0; w < 80; w++) {
            dump(); tick(); cycle++;
            if (top.out_valid_o) break;
        }
        dump(); tick(); cycle++;
        done++;
    }
    fclose(fp);
    return 0;
}
