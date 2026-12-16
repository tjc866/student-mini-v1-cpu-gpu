// SPDX-License-Identifier: Apache-2.0
// q22_requantize_int8 的流水线版本 v5：
//   S0: 寄存输入
//   S1: 指数/尾数/幅值/移位量/合法标志
//   S2: 48→81 位桶形移位（只移位）
//   S3: 溢出比较 + 余数/商初始化
//   S4..S17: 7 次迭代 × 2（比较 / 减法）
//   S18: RNE + 饱和
// 延迟 19 拍。
module q22_requantize_int8_pipe (
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic        en_i,
  input  logic signed [47:0] value_q22_i,
  input  logic        [31:0] scale_i,
  output logic signed  [7:0] value_i8_o,
  output logic               invalid_scale_o,
  output logic               valid_o
);
  // ---- S0：输入寄存 ----
  logic [47:0] val_q;
  logic [31:0] scale_q;

  // ---- S1 组合：指数/尾数/幅值/移位量 ----
  logic [23:0] sig_c;
  logic        invalid_c;
  logic        sign_c;
  logic [47:0] mag_c;
  logic [8:0]  shift_c;
  always_comb begin
    sig_c = {1'b1, scale_q[22:0]};
    invalid_c = scale_q[31] || scale_q[30:23] == 8'h00 || scale_q[30:23] == 8'hff ||
                (scale_q < 32'h37800000) || (scale_q > 32'h47800000);
    sign_c = val_q[47];
    mag_c = val_q[47] ? (~val_q + 1'b1) : val_q;
    shift_c = 9'd128 - {1'b0, scale_q[30:23]};
  end

  // ---- S1 寄存器 ----
  logic [23:0] sig_q1;
  logic        invalid_q1, sign_q1;
  logic [47:0] mag_q1;
  logic [8:0]  shift_q1;

  // ---- S2 组合：桶形移位 ----
  logic [80:0] num_c;
  always_comb begin
    num_c = '0;
    if (!invalid_q1) begin
      if (!shift_q1[8]) num_c = {33'd0, mag_q1} << shift_q1[7:0];
      else              num_c = {33'd0, mag_q1} >> (8'd0 - shift_q1[7:0]);
    end
  end

  // ---- S2 寄存器（移位后的 81 位）----
  logic [80:0] num_q2;
  logic [23:0] sig_q2;
  logic        invalid_q2, sign_q2;

  // ---- S3 组合：溢出比较 ----
  logic overflow_c;
  always_comb begin
    overflow_c = (num_q2[80:31] != 50'd0) ||
                 (num_q2[30:0] >= ({24'd0, sig_q2} << 7));
  end

  // ---- 流水寄存器（阶段 0..18）----
  logic        v      [0:18];
  logic        inv    [0:18];
  logic        ovf    [0:18];
  logic        sgn    [0:18];
  logic [23:0] sig    [0:18];
  logic [30:0] rem    [0:18];
  logic [6:0]  quo    [0:18];
  logic        cmpv   [0:18];
  logic [7:0]  res    [0:18];

  // S18 舍入组合（从阶段 17）
  logic [31:0] rem2_c;
  logic        rb_c;
  logic [7:0]  rounded_c;
  logic [7:0]  sat_c;
  always_comb begin
    rem2_c = {1'b0, rem[17]} << 1;
    rb_c = (rem2_c > {8'd0, sig[17]}) ||
           ((rem2_c == {8'd0, sig[17]}) && quo[17][0]);
    rounded_c = {1'b0, quo[17]} + rb_c;
    if (ovf[17] || rounded_c >= 8'd128) sat_c = sgn[17] ? 8'h80 : 8'h7f;
    else sat_c = sgn[17] ? (8'd0 - rounded_c) : rounded_c;
  end

  integer k;
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      val_q <= '0; scale_q <= '0;
      sig_q1 <= '0; invalid_q1 <= 1'b0; sign_q1 <= 1'b0; mag_q1 <= '0; shift_q1 <= '0;
      num_q2 <= '0; sig_q2 <= '0; invalid_q2 <= 1'b0; sign_q2 <= 1'b0;
      for (k = 0; k <= 18; k = k + 1) begin
        v[k] <= 1'b0; inv[k] <= 1'b0; ovf[k] <= 1'b0; sgn[k] <= 1'b0;
        sig[k] <= '0; rem[k] <= '0; quo[k] <= '0; cmpv[k] <= 1'b0; res[k] <= '0;
      end
    end else if (en_i) begin
      // S0
      val_q   <= value_q22_i;
      scale_q <= scale_i;
      // S1
      sig_q1     <= sig_c;
      invalid_q1 <= invalid_c;
      sign_q1    <= sign_c;
      mag_q1     <= mag_c;
      shift_q1   <= shift_c;
      // S2（移位）
      num_q2     <= num_c;
      sig_q2     <= sig_q1;
      invalid_q2 <= invalid_q1;
      sign_q2    <= sign_q1;
      // S3（溢出比较 + 余数/商初值）
      v[3]   <= 1'b1;
      inv[3] <= invalid_q2;
      ovf[3] <= overflow_c;
      sgn[3] <= sign_q2;
      sig[3] <= sig_q2;
      rem[3] <= num_q2[30:0];
      quo[3] <= '0;
      // S4..S17：7 次迭代 × 2
      for (k = 1; k <= 7; k = k + 1) begin
        // compare at idx 2k+2 (from 2k+1)
        v[2*k+2]    <= v[2*k+1];
        inv[2*k+2]  <= inv[2*k+1];
        ovf[2*k+2]  <= ovf[2*k+1];
        sgn[2*k+2]  <= sgn[2*k+1];
        sig[2*k+2]  <= sig[2*k+1];
        rem[2*k+2]  <= rem[2*k+1];
        quo[2*k+2]  <= quo[2*k+1];
        cmpv[2*k+2] <= (rem[2*k+1] >= ({7'd0, sig[2*k+1]} << (7 - k)));
        // apply at idx 2k+3 (from 2k+2)
        v[2*k+3]    <= v[2*k+2];
        inv[2*k+3]  <= inv[2*k+2];
        ovf[2*k+3]  <= ovf[2*k+2];
        sgn[2*k+3]  <= sgn[2*k+2];
        sig[2*k+3]  <= sig[2*k+2];
        rem[2*k+3]  <= cmpv[2*k+2] ? (rem[2*k+2] - ({7'd0, sig[2*k+2]} << (7 - k))) : rem[2*k+2];
        quo[2*k+3]  <= quo[2*k+2] | ({6'd0, cmpv[2*k+2]} << (7 - k));
      end
      // S18
      v[18] <= v[17]; inv[18] <= inv[17]; ovf[18] <= ovf[17]; sgn[18] <= sgn[17];
      sig[18] <= sig[17]; rem[18] <= rem[17]; quo[18] <= quo[17];
      res[18] <= sat_c;
    end
  end

  assign valid_o = v[18];
  assign invalid_scale_o = inv[18];
  assign value_i8_o = $signed(res[18]);
endmodule
