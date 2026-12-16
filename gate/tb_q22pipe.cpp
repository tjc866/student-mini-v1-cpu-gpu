// q22_requantize_int8_pipe 的 per-cycle dump（用于门级比对）。
// 输出格式：cycle value_q22 scale out i8 inv valid
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include "Vq22_requantize_int8_pipe.h"

int main(int argc, char** argv) {
    const char* vecfile = argc > 1 ? argv[1] : "tb_vec.hex";
    const char* out = argc > 2 ? argv[2] : "q22dump.txt";
    FILE* fv = fopen(vecfile, "r");
    FILE* fp = fopen(out, "w");
    if (!fv || !fp) { fprintf(stderr, "open fail\n"); return 1; }
    Vq22_requantize_int8_pipe top;
    top.clk_i = 0; top.rst_ni = 0; top.value_q22_i = 0; top.scale_i = 0;
    auto tick = [&]() { top.clk_i = 0; top.eval(); top.clk_i = 1; top.eval(); };
    long cycle = 0;
    for (int i = 0; i < 5; i++) { tick(); cycle++; }
    top.rst_ni = 1;
    auto dump = [&]() {
        fprintf(fp, "%ld %llu %u %u %u %u\n", cycle,
            (unsigned long long)(top.value_q22_i),
            (unsigned)top.scale_i, (unsigned)(top.value_i8_o & 0xff),
            (unsigned)top.invalid_scale_o, (unsigned)top.valid_o);
    };
    char line[256];
    int n = 0;
    while (fgets(line, sizeof line, fv)) {
        if (line[0] == '#' || line[0] == '\n') continue;
        if (strlen(line) < 32) continue;
        char vb[17], sb[9], ob[3];
        memcpy(vb, line, 16); vb[16] = 0;
        memcpy(sb, line+16, 8); sb[8] = 0;
        memcpy(ob, line+24, 2); ob[2] = 0;
        uint64_t value = strtoull(vb, 0, 16);
        uint32_t scale = (uint32_t)strtoul(sb, 0, 16);
        int op = (int)(strtol(ob, 0, 16) >> 4) & 0xf;
        if (op != 1) continue;
        top.value_q22_i = (uint64_t)value;   // 48-bit in low bits
        top.scale_i = scale;
        // 每个向量给 20 拍，把每周期都 dump（含复位/启动）
        for (int w = 0; w < 20; w++) { dump(); tick(); cycle++; }
        n++;
    }
    fclose(fv); fclose(fp);
    printf("q22 pipe vectors=%d cycles=%ld\n", n, cycle);
    return 0;
}
