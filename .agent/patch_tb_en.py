from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'

# gate tb: en_i = 1
p = Path(ROOT + '/gate/tb_lane.cpp')
t = p.read_text()
if 'en_i' not in t:
    t = t.replace("    top.clk_i = 0; top.rst_ni = 0; top.in_valid_i = 0;",
                  "    top.clk_i = 0; top.rst_ni = 0; top.in_valid_i = 0; top.en_i = 1;")
    p.write_text(t)
    print('gate tb: en_i=1')

# gpu tb: .en_i(1'b1)
p = Path(ROOT + '/gpu/tb/tb_w8a8_lane.sv')
t = p.read_text()
if '.en_i' not in t:
    t = t.replace("""  w8a8_lane #(.LATENCY(LATENCY)) dut (
    .clk_i       (clk),
    .rst_ni      (rst_n),""",
"""  w8a8_lane #(.LATENCY(LATENCY)) dut (
    .clk_i       (clk),
    .rst_ni      (rst_n),
    .en_i        (1'b1),""")
    p.write_text(t)
    print('gpu tb: en_i=1')

# 其他 w8a8_lane 实例（gpu/tb/tb_sweep.sv 等）
p = Path(ROOT + '/gpu/tb/tb_sweep.sv')
if p.exists():
    t = p.read_text()
    if 'w8a8_lane' in t and '.en_i' not in t:
        print('NOTE: tb_sweep.sv instantiates w8a8_lane without en_i — needs manual check')
