// GPU 侧的单线程换算单元：Q5.11 与 RQ8 两条原语。
//
// 接口按 Vortex 的用法设计：每周期可以送入一个新操作，LATENCY 拍之后出结果。
// 算术复用包里已验证过的两个模块（与软件逐位一致，4741 条向量验过），
// 这一层只负责“流式化”——寄存器切分、valid 对齐、状态编码。
//
// 与 CPU 版 MMIO 的差别：CPU 走总线一次算一个，GPU 每线程每周期都可能有新操作，
// 所以这里用 valid 流水线，而不是 start/busy/done 握手。
//
// 后续接 VX_alu_muldiv 时，把 in_* 接到该线程的操作数、out_* 接进结果仲裁即可；
// 若要真的做到 11 级全流水，在这里继续插寄存器并把算术拆段即可（LATENCY 可调）。
module w8a8_lane #(
  parameter int LATENCY = 4
) (
  input  logic        clk_i,
  input  logic        rst_ni,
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
  // ---- 组合算术 ----------------------------------------------------------
  logic signed [15:0] q5_11;
  logic               scale_valid;
  logic signed  [7:0] i8;
  logic               invalid_scale;

  logic [47:0] value48;
  logic        hi_misfit;

  assign value48   = in_value_i[47:0];
  assign hi_misfit = (in_value_i[63:48] != {16{in_value_i[47]}});

  int32_scale_to_q5_11 u_q511 (
    .value_i       (in_value_i[31:0]),
    .scale_i       (in_scale_i),
    .q5_11_o       (q5_11),
    .scale_valid_o (scale_valid)
  );

  q22_requantize_int8 u_rq (
    .value_q22_i     (value48),
    .scale_i         (in_scale_i),
    .value_i8_o      (i8),
    .invalid_scale_o (invalid_scale)
  );

  // ---- 结果打包 ----------------------------------------------------------
  logic [31:0] result_d;
  logic [1:0]  status_d;

  always_comb begin
    if (in_op_i[0]) begin
      result_d = {{24{i8[7]}}, i8};
      status_d = invalid_scale ? 2'd1 : (hi_misfit ? 2'd2 : 2'd0);
    end else begin
      result_d = {{16{q5_11[15]}}, q5_11};
      status_d = !scale_valid ? 2'd1 : 2'd0;
    end
  end

  // ---- 流水线：valid / 结果 / 状态 对齐 ----------------------------------
  // LATENCY = 1 时不插寄存器（纯组合 + 单拍 valid）。
  generate
    if (LATENCY <= 1) begin : g_no_reg
      assign out_valid_o  = in_valid_i;
      assign out_result_o = result_d;
      assign out_status_o = status_d;
    end else begin : g_reg
      logic [LATENCY-1:0] valid_q;
      logic [31:0]        result_q [0:LATENCY-2];
      logic [1:0]         status_q [0:LATENCY-2];

      always_ff @(posedge clk_i or negedge rst_ni) begin
        if (!rst_ni) begin
          valid_q <= '0;
        end else begin
          valid_q <= {valid_q[LATENCY-2:0], in_valid_i};
        end
      end

      always_ff @(posedge clk_i) begin
        result_q[0] <= result_d;
        status_q[0] <= status_d;
        for (int s = 1; s < LATENCY - 1; s++) begin
          result_q[s] <= result_q[s-1];
          status_q[s] <= status_q[s-1];
        end
      end

      // valid 与数据必须同索引：result_q[k] 与 valid_q[k] 描述同一笔操作。
      // 早期版本用了 valid_q[LATENCY-1]、result_q[LATENCY-2]，导致输出整体
      // 错开一拍（每个结果都是下一笔的），由 4741 条向量测试发现。
      assign out_valid_o  = valid_q[LATENCY-2];
      assign out_result_o = result_q[LATENCY-2];
      assign out_status_o = status_q[LATENCY-2];
    end
  endgenerate
endmodule
