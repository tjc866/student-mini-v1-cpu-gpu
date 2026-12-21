from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gpu/tb/tb_w8a8_lane.sv')
t = p.read_text()
if '.en_i' not in t:
    t = t.replace("  w8a8_lane #(.LATENCY(LATENCY)) dut (\n    .clk_i       (clk),\n    .rst_ni      (rst_n),",
                  "  w8a8_lane #(.LATENCY(LATENCY)) dut (\n    .clk_i       (clk),\n    .rst_ni      (rst_n),\n    .en_i        (1'b1),")
    p.write_text(t)
    print('tb_w8a8_lane: en_i=1 added')
else:
    print('already')
