from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'

# ---------- q511 pipe ----------
p = Path(ROOT + '/sources/shared/rtl/int32_scale_to_q5_11_pipe.sv')
t = p.read_text()
if 'en_i' not in t:
    t = t.replace("""  input  logic                clk_i,
  input  logic                rst_ni,
  input  logic signed [31:0]  value_i,""",
"""  input  logic                clk_i,
  input  logic                rst_ni,
  input  logic                en_i,
  input  logic signed [31:0]  value_i,""")
    t = t.replace("""    end else begin
      // S0
      v_q[0] <= 1'b1;""",
"""    end else if (en_i) begin
      // S0
      v_q[0] <= 1'b1;""")
    p.write_text(t)
    print('q511 pipe: en_i added')
else:
    print('q511 pipe: already')

# ---------- q22 pipe ----------
p = Path(ROOT + '/sources/shared/rtl/q22_requantize_int8_pipe.sv')
t = p.read_text()
if 'en_i' not in t:
    t = t.replace("""  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic signed [47:0] value_q22_i,""",
"""  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic        en_i,
  input  logic signed [47:0] value_q22_i,""")
    t = t.replace("""    end else begin
      // S0
      val_q   <= value_q22_i;""",
"""    end else if (en_i) begin
      // S0
      val_q   <= value_q22_i;""")
    p.write_text(t)
    print('q22 pipe: en_i added')
else:
    print('q22 pipe: already')

# ---------- CPU mmio instantiation ----------
p = Path(ROOT + '/sources/shared/rtl/w8a8_mmio.sv')
t = p.read_text()
if 'en_i' not in t:
    t = t.replace("""  int32_scale_to_q5_11_pipe u_q511 (
    .clk_i         (clk_i),
    .rst_ni        (rst_ni),""",
"""  int32_scale_to_q5_11_pipe u_q511 (
    .clk_i         (clk_i),
    .rst_ni        (rst_ni),
    .en_i          (1'b1),""")
    t = t.replace("""  q22_requantize_int8_pipe u_rq (
    .clk_i           (clk_i),
    .rst_ni          (rst_ni),""",
"""  q22_requantize_int8_pipe u_rq (
    .clk_i           (clk_i),
    .rst_ni          (rst_ni),
    .en_i            (1'b1),""")
    p.write_text(t)
    print('w8a8_mmio: en_i tied 1')
else:
    print('w8a8_mmio: already')

# ---------- GPU lane ----------
p = Path(ROOT + '/gpu/rtl/w8a8_lane.sv')
t = p.read_text()
if 'en_i' not in t:
    t = t.replace("""  input  logic        clk_i,
  input  logic        rst_ni,
  // 输入侧""",
"""  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic        en_i,            // 流水 enable（与上游 mul 流水同步停）
  // 输入侧""")
    t = t.replace("""  int32_scale_to_q5_11_pipe u_q511 (
    .clk_i       (clk_i),
    .rst_ni      (rst_ni),""",
"""  int32_scale_to_q5_11_pipe u_q511 (
    .clk_i       (clk_i),
    .rst_ni      (rst_ni),
    .en_i        (en_i),""")
    t = t.replace("""  q22_requantize_int8_pipe u_rq (
    .clk_i           (clk_i),
    .rst_ni          (rst_ni),""",
"""  q22_requantize_int8_pipe u_rq (
    .clk_i           (clk_i),
    .rst_ni          (rst_ni),
    .en_i            (en_i),""")
    # 本模块自己的延迟链也 gate 住
    t = t.replace("  always_ff @(posedge clk_i) begin\n    q5d[0] <= q5_11_w;",
                  "  always_ff @(posedge clk_i) begin\n    if (en_i) begin\n    q5d[0] <= q5_11_w;")
    t = t.replace("""      opd[s] <= opd[s-1];
      hid[s] <= hid[s-1];
    end
  end""",
"""      opd[s] <= opd[s-1];
      hid[s] <= hid[s-1];
    end
    end
  end""")
    t = t.replace("""  logic vd [0:18];
  always_ff @(posedge clk_i) begin
    vd[0] <= in_valid_i;
    for (int s = 1; s < 19; s++) vd[s] <= vd[s-1];
  end""",
"""  logic vd [0:18];
  always_ff @(posedge clk_i) begin
    if (en_i) begin
      vd[0] <= in_valid_i;
      for (int s = 1; s < 19; s++) vd[s] <= vd[s-1];
    end
  end""")
    p.write_text(t)
    print('gpu lane: en_i added')
else:
    print('gpu lane: already')

# ---------- copies into vortex ----------
import shutil
for src, dst in [
    (ROOT + '/sources/shared/rtl/int32_scale_to_q5_11_pipe.sv',
     ROOT + '/sources/third_party/src/vortex/hw/rtl/core/int32_scale_to_q5_11_pipe.sv'),
    (ROOT + '/sources/shared/rtl/q22_requantize_int8_pipe.sv',
     ROOT + '/sources/third_party/src/vortex/hw/rtl/core/q22_requantize_int8_pipe.sv'),
    (ROOT + '/gpu/rtl/w8a8_lane.sv',
     ROOT + '/sources/third_party/src/vortex/hw/rtl/core/w8a8_lane.sv'),
]:
    shutil.copyfile(src, dst)
print('copies synced to vortex')

# ---------- vortex lane instantiation: en_i = mul_ready_in ----------
p = Path(ROOT + '/sources/third_party/src/vortex/hw/rtl/core/VX_alu_muldiv.sv')
t = p.read_text()
if '.en_i' not in t:
    t = t.replace("""        ) lane (
            .clk_i        (clk),
            .rst_ni       (~reset),
            .in_valid_i   (execute_if.valid && is_w8a8_op && execute_if.ready),""",
"""        ) lane (
            .clk_i        (clk),
            .rst_ni       (~reset),
            .en_i         (mul_ready_in),
            .in_valid_i   (execute_if.valid && is_w8a8_op && execute_if.ready),""")
    p.write_text(t)
    print('vortex lane: en_i=mul_ready_in')
else:
    print('vortex lane: already')
