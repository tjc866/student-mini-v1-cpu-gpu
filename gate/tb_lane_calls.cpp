// Verilator testbench for w8a8_lane: replay the lane transactions captured from the
// GPU 1000-question (w8a8ops -w) Vortex run. Same dump format as tb_lane.cpp.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include "Vw8a8_lane.h"

int main(int argc, char** argv) {
    if (argc < 3) { printf("usage: %s calls.txt out.txt\n", argv[0]); return 1; }
    FILE* cf = fopen(argv[1], "r");
    if (!cf) { printf("cannot open %s\n", argv[1]); return 1; }
    FILE* fp = fopen(argv[2], "w");
    if (!fp) { printf("cannot open %s\n", argv[2]); return 1; }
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

    unsigned long long v; unsigned s; long cyc;
    // 8 warmup ops (same pattern as tb_lane) to fill the pipeline
    for (int wu = 0; wu < 8; wu++) {
        if (fscanf(cf, "%ld %llx %x", &cyc, &v, &s) != 3) break;
        top.in_valid_i = 1; top.in_op_i = 0;
        top.in_value_i = v; top.in_scale_i = s;
        dump(); tick(); cycle++;
    }
    top.in_valid_i = 0; dump(); tick(); cycle++;
    long done = 0;
    while (fscanf(cf, "%ld %llx %x", &cyc, &v, &s) == 3) {
        top.in_valid_i = 1; top.in_op_i = 0;
        top.in_value_i = v; top.in_scale_i = s;
        dump(); tick(); cycle++;
        top.in_valid_i = 0;
        dump(); tick(); cycle++;
        for (int w = 0; w < 80; w++) {
            dump(); tick(); cycle++;
            if (top.out_valid_o) break;
        }
        dump(); tick(); cycle++;
        done++;
    }
    fclose(cf); fclose(fp);
    printf("replayed %ld calls, %ld cycles\n", done, cycle);
    return 0;
}
