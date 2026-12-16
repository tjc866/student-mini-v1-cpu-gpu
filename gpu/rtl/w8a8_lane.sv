// GPU 侧的单线程换算单元：Q5.11 与 RQ8 两条原语。流水版（2026-12-16）。
//
// 原版把两个原语做成**组合**逻辑（单周期 59 ns 路径，WNS −350.90 ns）。
// 现在改用**流水线版**原语：q5_11 9 拍、q22 19 拍；q5_11 的输出再延迟 10 拍，
// 两条路对齐到 19 拍。模块总延迟 = 19 拍（LATENCY 参数保留兼容，数值不再使用）。
//
// W8A8_BYPASS=1：把输入值【经过同样的寄存器链】送到输出，用来单独验证
// "操作数 -> 写回"这条通路。
// W8A8_CONST=1：输出恒为 32'hDEADBEEF，用来单独验证 "lane -> 写回" 这一段。
`ifndef W8A8_CONST
`define W8A8_CONST 0
`endif
`ifndef W8A8_BYPASS
`define W8A8_BYPASS 0
`endif
`ifndef W8A8_DIAG
`define W8A8_DIAG 0
`endif

module w8a8_lane #(
  parameter int LATENCY = 19
) (
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic        en_i,            // 流水 enable（与上游 mul 流水同步停）
  // 输入侧
  input  logic        in_valid_i,
  input  logic [1:0]  in_op_i,         // 0 = Q511, 1 = RQ8
  input  logic [63:0] in_value_i,
  input  logic [31:0] in_scale_i,      // FP32 位模式
  // 输出侧
  output logic        out_valid_o,
  output logic [31:0] out_result_o,    // 符号扩展到 32 位
  output logic [1:0]  out_status_o     // 0 正常 / 1 缩放非法 / 2 值超出 48 位
);
  localparam int DLY = 10;   // q511(9 拍) → 19 拍对齐

  logic [47:0] value48;
  logic        hi_misfit;

  assign value48   = in_value_i[47:0];
  assign hi_misfit = (in_value_i[63:48] != {16{in_value_i[47]}});

  // ---- 流水线算术 ----------------------------------------------------------
  logic signed [15:0] q5_11_w;
  logic               scale_valid_w;
  logic signed  [7:0] i8_w;
  logic               invalid_scale_w;
  logic               v5_w, v22_w;

  int32_scale_to_q5_11_pipe u_q511 (
    .clk_i       (clk_i),
    .rst_ni      (rst_ni),
    .en_i        (en_i),
    .value_i     (in_value_i[31:0]),
    .scale_i     (in_scale_i),
    .q5_11_o     (q5_11_w),
    .scale_valid_o (scale_valid_w),
    .valid_o     (v5_w)
  );

  q22_requantize_int8_pipe u_rq (
    .clk_i           (clk_i),
    .rst_ni          (rst_ni),
    .en_i            (en_i),
    .value_q22_i     (value48),
    .scale_i         (in_scale_i),
    .value_i8_o      (i8_w),
    .invalid_scale_o (invalid_scale_w),
    .valid_o         (v22_w)
  );

  // ---- q511 对齐：延迟 10 拍 ------------------------------------------------
  logic signed [15:0] q5d [0:DLY-1];
  logic               svd [0:DLY-1];
  logic               v5d [0:DLY-1];
  logic               opd [0:18];
  logic               hid [0:18];

  always_ff @(posedge clk_i) begin
    if (en_i) begin
    q5d[0] <= q5_11_w;
    svd[0] <= scale_valid_w;
    v5d[0] <= v5_w;
    for (int s = 1; s < DLY; s++) begin
      q5d[s] <= q5d[s-1];
      svd[s] <= svd[s-1];
      v5d[s] <= v5d[s-1];
    end
    opd[0] <= in_op_i[0];
    hid[0] <= hi_misfit;
    for (int s = 1; s < 19; s++) begin
      opd[s] <= opd[s-1];
      hid[s] <= hid[s-1];
    end
    end
  end

  // ---- 结果打包（对齐后，19 拍）--------------------------------------------
  logic [31:0] result_d;
  logic [1:0]  status_d;
  logic        op_d;
  logic        hi_d;

  assign op_d = opd[18];
  assign hi_d = hid[18];

  always_comb begin
    if (op_d) begin
      result_d = {{24{i8_w[7]}}, i8_w};
      status_d = invalid_scale_w ? 2'd1 : (hi_d ? 2'd2 : 2'd0);
    end else begin
      result_d = {{16{q5d[DLY-1][15]}}, q5d[DLY-1]};
      status_d = !svd[DLY-1] ? 2'd1 : 2'd0;
    end
  end

  // valid 用 in_valid_i 延迟 19 拍生成（两个原语的 valid_o 复位后恒为 1，不能用）
  logic vd [0:18];
  always_ff @(posedge clk_i) begin
    if (en_i) begin
      vd[0] <= in_valid_i;
      for (int s = 1; s < 19; s++) vd[s] <= vd[s-1];
    end
  end
  logic v_out;
  assign v_out = vd[18];

  assign out_valid_o  = v_out;
  assign out_result_o = (`W8A8_DIAG != 0)   ? {in_scale_i[31:16], in_value_i[15:0]} :
                        (`W8A8_CONST != 0)  ? 32'hDEADBEEF :
                        (`W8A8_BYPASS != 0) ? 32'h0 : result_d;
  assign out_status_o = status_d;
endmodule
