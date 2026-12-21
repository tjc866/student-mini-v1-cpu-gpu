from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/tb_vec_mmio_dbg.cpp')
t = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/tb_vec_mmio.cpp').read_text()
old = "        dump(); tick(); cycle++;\n        for (int w = 0; w < 40; w++) {"
new = ("        dump(); tick(); cycle++;\n"
       "        if (cycle == 7307) {\n"
       "            fprintf(stderr, \"RTLDBG cycle=%ld sh_q0_bit7=%d\", cycle, (int)top.rootp->w8a8_mmio__DOT__u_q511__DOT__sh_q[0]);\n"
       "            unsigned v = 0; for (int b = 0; b < 9; b++) v |= ((unsigned)(top.rootp->w8a8_mmio__DOT__u_q511__DOT__sh_q[b] & 1)) << b;\n"
       "            fprintf(stderr, \" sh_q0=0x%x\\n\", v);\n"
       "        }\n"
       "        for (int w = 0; w < 40; w++) {")
assert old in t
p.write_text(t.replace(old, new, 1))
print('patched tb debug copy')
