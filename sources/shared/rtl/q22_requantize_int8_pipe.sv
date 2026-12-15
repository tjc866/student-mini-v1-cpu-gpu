// SPDX-License-Identifier: Apache-2.0
// q22_requantize_int8 的流水线版本：7 级迭代每级一拍。
//   S0: 预处理（指数/尾数/移位/溢出）
//   S1..S7: 7 次恢复迭代（i = 6 .. 0）
//   S8: RNE + 饱和 + 符号
// 输入到输出延迟 9 拍（valid_o）。
module q22_requantize_int8_pipe (
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic signed [47:0] value_q22_i,
  input  logic        [31:0] scale_i,
  output logic signed  [7:0] value_i8_o,
  output logic               invalid_scale_o,
  output logic               valid_o
);
  localparam int LAT = 8;

  // ---- S0 组合 ----
  logic [7:0]  exponent_c;
  logic [23:0] significand_c;
  logic        invalid_c;
  logic [47:0] magnitude_c;
  logic [80:0] numerator_c;
  logic        overflow_c;
  integer      shift_c;
  always_comb begin
    exponent_c = scale_i[30:23];
    significand_c = {1'b1, scale_i[22:0]};
    invalid_c = scale_i[31] || exponent_c == 0 || exponent_c == 8'hff ||
                (scale_i < 32'h37800000) || (scale_i > 32'h47800000);
    magnitude_c = value_q22_i[47] ? (~value_q22_i + 1'b1) : value_q22_i;
    numerator_c = '0;
    shift_c = 128 - {24'd0, exponent_c};
    if (!invalid_c) begin
      if (shift_c >= 0) numerator_c = {33'd0, magnitude_c} << shift_c;
      else              numerator_c = {33'd0, magnitude_c} >> (-shift_c);
    end
    overflow_c = (numerator_c[80:31] != 50'd0) ||
                 (numerator_c[30:0] >= ({24'd0, significand_c} << 7));
  end

  // ---- 流水寄存器 ----
  logic        v_q   [0:LAT];
  logic        inv_q [0:LAT];
  logic        ovf_q [0:LAT];
  logic        sign_q[0:LAT];
  logic [23:0] sig_q [0:LAT];
  logic [30:0] rem_q [0:LAT];
  logic [6:0]  quo_q [0:LAT];
  logic [7:0]  res_q [0:LAT];

  // S8 的舍入（组合，来自 S7 输出）
  logic [31:0] rem2_c;
  logic        rb_c;
  logic [7:0]  rounded_c;
  logic [7:0]  sat_c;
  always_comb begin
    rem2_c = {1'b0, rem_q[7]} << 1;
    rb_c = (rem2_c > {8'd0, sig_q[7]}) ||
           ((rem2_c == {8'd0, sig_q[7]}) && quo_q[7][0]);
    rounded_c = {1'b0, quo_q[7]} + rb_c;
    if (ovf_q[7] || rounded_c >= 8'd128)
      sat_c = sign_q[7] ? 8'h80 : 8'h7f;
    else
      sat_c = sign_q[7] ? (8'd0 - rounded_c) : rounded_c;
  end

  integer k;
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      for (k = 0; k <= LAT; k = k + 1) begin
        v_q[k]    <= 1'b0;
        inv_q[k]  <= 1'b0;
        ovf_q[k]  <= 1'b0;
        sign_q[k] <= 1'b0;
        sig_q[k]  <= '0;
        rem_q[k]  <= '0;
        quo_q[k]  <= '0;
        res_q[k]  <= '0;
      end
    end else begin
      // S0
      v_q[0]    <= 1'b1;
      inv_q[0]  <= invalid_c;
      ovf_q[0]  <= overflow_c;
      sign_q[0] <= value_q22_i[47];
      sig_q[0]  <= significand_c;
      rem_q[0]  <= numerator_c[30:0];
      quo_q[0]  <= '0;

      // S1..S7：迭代 i = 7-k（6,5,4,3,2,1,0）
      for (k = 1; k <= 7; k = k + 1) begin
        v_q[k]    <= v_q[k-1];
        inv_q[k]  <= inv_q[k-1];
        ovf_q[k]  <= ovf_q[k-1];
        sign_q[k] <= sign_q[k-1];
        sig_q[k]  <= sig_q[k-1];
        rem_q[k]  <= rem_q[k-1];
        quo_q[k]  <= quo_q[k-1];
        if (rem_q[k-1] >= ({7'd0, sig_q[k-1]} << (7 - k))) begin
          rem_q[k]        <= rem_q[k-1] - ({7'd0, sig_q[k-1]} << (7 - k));
          quo_q[k][7-k]   <= 1'b1;
        end
      end

      // S8
      v_q[8]    <= v_q[7];
      inv_q[8]  <= inv_q[7];
      ovf_q[8]  <= ovf_q[7];
      sign_q[8] <= sign_q[7];
      sig_q[8]  <= sig_q[7];
      rem_q[8]  <= rem_q[7];
      quo_q[8]  <= quo_q[7];
      res_q[8]  <= sat_c;
    end
  end

  assign valid_o = v_q[LAT];
  assign invalid_scale_o = inv_q[LAT];
  assign value_i8_o = $signed(res_q[LAT]);
endmodule
