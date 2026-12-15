// SPDX-License-Identifier: Apache-2.0
// q22_requantize_int8 的流水线版本 v3：
//   S0: 寄存输入（value/scale）
//   S1: 移位/溢出判定（48→81 位桶形移位 + 溢出比较）
//   S2..S15: 7 次迭代 × 2（比较 / 减法）
//   S16: RNE + 饱和
// 输入到输出 17 拍。
module q22_requantize_int8_pipe (
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic signed [47:0] value_q22_i,
  input  logic        [31:0] scale_i,
  output logic signed  [7:0] value_i8_o,
  output logic               invalid_scale_o,
  output logic               valid_o
);
  // ---- S0：寄存输入 ----
  logic [47:0] val_q;
  logic [31:0] scale_q;
  // ---- S1 组合（从 S0 的寄存器）----
  logic [7:0]  exponent_c;
  logic [23:0] significand_c;
  logic        invalid_c;
  logic [47:0] magnitude_c;
  logic [80:0] numerator_c;
  logic        overflow_c;
  logic        sign_c;
  integer      shift_c;
  always_comb begin
    exponent_c = scale_q[30:23];
    significand_c = {1'b1, scale_q[22:0]};
    invalid_c = scale_q[31] || exponent_c == 0 || exponent_c == 8'hff ||
                (scale_q < 32'h37800000) || (scale_q > 32'h47800000);
    sign_c = val_q[47];
    magnitude_c = val_q[47] ? (~val_q + 1'b1) : val_q;
    numerator_c = '0;
    shift_c = 128 - {24'd0, exponent_c};
    if (!invalid_c) begin
      if (shift_c >= 0) numerator_c = {33'd0, magnitude_c} << shift_c;
      else              numerator_c = {33'd0, magnitude_c} >> (-shift_c);
    end
    overflow_c = (numerator_c[80:31] != 50'd0) ||
                 (numerator_c[30:0] >= ({24'd0, significand_c} << 7));
  end

  // ---- 流水寄存器（0..16）----
  logic        v      [0:16];
  logic        inv    [0:16];
  logic        ovf    [0:16];
  logic        sgn    [0:16];
  logic        vld    [0:16];
  logic [23:0] sig    [0:16];
  logic [30:0] rem    [0:16];
  logic [6:0]  quo    [0:16];
  logic        cmpv   [0:16];
  logic [7:0]  res    [0:16];

  // S16 舍入组合（从阶段 15）
  logic [31:0] rem2_c;
  logic        rb_c;
  logic [7:0]  rounded_c;
  logic [7:0]  sat_c;
  always_comb begin
    rem2_c = {1'b0, rem[15]} << 1;
    rb_c = (rem2_c > {8'd0, sig[15]}) ||
           ((rem2_c == {8'd0, sig[15]}) && quo[15][0]);
    rounded_c = {1'b0, quo[15]} + rb_c;
    if (ovf[15] || rounded_c >= 8'd128) sat_c = sgn[15] ? 8'h80 : 8'h7f;
    else sat_c = sgn[15] ? (8'd0 - rounded_c) : rounded_c;
  end

  integer k;
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      val_q <= '0; scale_q <= '0;
      for (k = 0; k <= 16; k = k + 1) begin
        v[k] <= 1'b0; inv[k] <= 1'b0; ovf[k] <= 1'b0; sgn[k] <= 1'b0;
        sig[k] <= '0; rem[k] <= '0; quo[k] <= '0; cmpv[k] <= 1'b0; res[k] <= '0;
      end
    end else begin
      // S0：寄存输入
      val_q   <= value_q22_i;
      scale_q <= scale_i;
      // S1：从 S0 的寄存器算 移位/溢出
      v[1]   <= 1'b1;
      inv[1] <= invalid_c;
      ovf[1] <= overflow_c;
      sgn[1] <= sign_c;
      sig[1] <= significand_c;
      rem[1] <= numerator_c[30:0];
      quo[1] <= '0;
      // S2..S15：7 次迭代 × 2
      for (k = 1; k <= 7; k = k + 1) begin
        // compare stage at idx 2k
        v[2*k]    <= v[2*k-1];
        inv[2*k]  <= inv[2*k-1];
        ovf[2*k]  <= ovf[2*k-1];
        sgn[2*k]  <= sgn[2*k-1];
        sig[2*k]  <= sig[2*k-1];
        rem[2*k]  <= rem[2*k-1];
        quo[2*k]  <= quo[2*k-1];
        cmpv[2*k] <= (rem[2*k-1] >= ({7'd0, sig[2*k-1]} << (7 - k)));
        // apply stage at idx 2k+1
        v[2*k+1]    <= v[2*k];
        inv[2*k+1]  <= inv[2*k];
        ovf[2*k+1]  <= ovf[2*k];
        sgn[2*k+1]  <= sgn[2*k];
        sig[2*k+1]  <= sig[2*k];
        rem[2*k+1]  <= cmpv[2*k] ? (rem[2*k] - ({7'd0, sig[2*k]} << (7 - k))) : rem[2*k];
        quo[2*k+1]  <= quo[2*k] | ({6'd0, cmpv[2*k]} << (7 - k));
      end
      // S16
      v[16] <= v[15]; inv[16] <= inv[15]; ovf[16] <= ovf[15]; sgn[16] <= sgn[15];
      sig[16] <= sig[15]; rem[16] <= rem[15]; quo[16] <= quo[15];
      res[16] <= sat_c;
    end
  end

  assign valid_o = v[16];
  assign invalid_scale_o = inv[16];
  assign value_i8_o = $signed(res[16]);
endmodule
