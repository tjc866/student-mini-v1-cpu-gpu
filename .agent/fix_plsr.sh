#!/usr/bin/env bash
# 把 pl_cnt 计数器换成移位寄存器（busy 标志），再验证。
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
python3 - <<'PY'
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/shared/rtl/w8a8_mmio.sv')
t = p.read_text()
old = '''  // ---- 流水线启动计数：寄存器（0..3）被写后，等流水线出结果 ----
  logic [4:0] pl_cnt;
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) pl_cnt <= 4'd0;
    else if (wr && adr_q[3:0] <= 4'h3) pl_cnt <= 5'd22;
    else if (pl_cnt != 4'd0) pl_cnt <= pl_cnt - 5'd1;
  end
  wire is_res_read = (adr_i[3:0] == 4'h5) && !we_i;'''
new = '''  // ---- 流水线忙标志：寄存器（0..3）被写后，移位寄存器拉高 22 拍 ----
  logic [21:0] pl_sr;
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) pl_sr <= '0;
    else if (wr && adr_q[3:0] <= 4'h3) pl_sr <= {pl_sr[20:0], 1'b1};
    else pl_sr <= {pl_sr[20:0], 1'b0};
  end
  wire pl_busy = |pl_sr;
  wire is_res_read = (adr_i[3:0] == 4'h5) && !we_i;'''
assert t.count(old) == 1
t = t.replace(old, new, 1)
t = t.replace("ack_q <= req && (!is_res_read || (pl_cnt == 5'd0));",
              "ack_q <= req && (!is_res_read || !pl_busy);")
p.write_text(t)
print('pl_cnt -> pl_sr shift register')
PY
grep -n "pl_sr\|pl_busy\|ack_q <= req" "$ROOT/sources/shared/rtl/w8a8_mmio.sv" | head -8
