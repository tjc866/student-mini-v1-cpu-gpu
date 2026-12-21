from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/variants/w8a8_lane_pipe.v')
t = p.read_text()
if 'tie_hi_n' not in t:
    assert ".D(1'h1)" in t, 'no .D(1\'h1) found'
    t = t.replace(".D(1'h1)", '.D(tie_hi_n)')
    # 在 module 体内加一个 tie 单元 + 声明
    i = t.index(');', t.index('module w8a8_lane')) + 2
    add = "\n  wire tie_hi_n;\n  sky130_fd_sc_hd__conb_1 __tie_hi (.HI(tie_hi_n), .LO());\n"
    t = t[:i] + add + t[i:]
    p.write_text(t)
    print('tie cell inserted into netlist')
else:
    print('already')
