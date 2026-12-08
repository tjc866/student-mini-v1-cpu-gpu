/* Cross-check the frozen C primitives against the vector file produced by
 * model/w8a8_model.py.  This is the cheapest possible proof that the Python
 * golden model really is the same function the firmware calls.
 *
 * Build (inside WSL, gcc is enough -- no EDA tools):
 *   gcc -O2 -I ../../sources/software -I ../../sources/software/include \
 *       c_harness.c ../../sources/software/operator_scalar.c -o c_harness
 *   ./c_harness ../vectors/w8a8_vectors.txt
 *
 * Exit code 0 = every row agrees.
 */
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#include "include/operator_scalar.h"

static float from_bits(uint32_t bits) {
    float value;
    memcpy(&value, &bits, sizeof value);
    return value;
}

int main(int argc, char **argv) {
    if (argc < 2) {
        fprintf(stderr, "usage: %s <vectors.txt>\n", argv[0]);
        return 2;
    }
    FILE *in = fopen(argv[1], "r");
    if (!in) {
        fprintf(stderr, "cannot open %s\n", argv[1]);
        return 2;
    }

    char line[256];
    unsigned long rows = 0, checked = 0, failed = 0;
    while (fgets(line, sizeof line, in)) {
        if (line[0] == '#' || line[0] == '\n') continue;
        int op, want_status;
        unsigned long long value;
        unsigned scale, want_result;
        if (sscanf(line, "%d %llx %x %d %x", &op, &value, &scale, &want_status, &want_result) != 5)
            continue;
        ++rows;

        int status;
        long got;
        unsigned width;
        if (op == 0) {
            int16_t result = 0;
            status = course_int32_scale_to_q5_11((int32_t)(uint32_t)value, from_bits(scale), &result);
            got = result;
            width = 0xFFFF;
        } else if (op == 1) {
            int8_t result = 0;
            status = course_q22_requantize_int8((int64_t)value, from_bits(scale), &result);
            got = result;
            width = 0xFF;
        } else {
            continue;
        }
        ++checked;
        /* The file stores the result as a zero-extended bit pattern of the
         * destination width, so compare bit patterns, not sign-extended values. */
        unsigned got_bits = (unsigned)got & width;
        unsigned want_bits = want_result & width;
        if (status != want_status || (status == 0 && got_bits != want_bits)) {
            if (failed < 20)
                fprintf(stderr, "MISMATCH op=%d value=0x%016llx scale=0x%08x: c(status %d, %ld) model(status %d, %u)\n",
                        op, value, scale, status, got, want_status, want_bits);
            ++failed;
        }
    }
    fclose(in);
    printf("%lu rows, %lu checked, %lu mismatches\n", rows, checked, failed);
    return failed ? 1 : 0;
}
