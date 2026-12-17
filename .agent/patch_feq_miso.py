import re
from pathlib import Path
B = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware')
p = B / 'sim_init.cpp'
t = p.read_text()
if 'miso=' in t:
    print('already')
else:
    t = t.replace('fprintf(stderr, "RTLDBG %ld pc=%08x booted=%d inc=%d dc_rsp=%08x wr=%d ib_adr=%08x ib_stb=%d ib_cyc=%d ib_ack=%d ib_we=%d\\n",',
                  'fprintf(stderr, "RTLDBG %ld pc=%08x booted=%d inc=%d dc_rsp=%08x wr=%d ib_adr=%08x ib_stb=%d ib_cyc=%d ib_ack=%d ib_we=%d miso=%08x\\n",', 1)
    t = t.replace('            (int)(v->__PVT__iBusWishbone_WE & 1));',
                  '            (int)(v->__PVT__iBusWishbone_WE & 1),\n            (unsigned)(v->__PVT__iBusWishbone_DAT_MISO_regNext));', 1)
    p.write_text(t)
    print('miso debug added')
