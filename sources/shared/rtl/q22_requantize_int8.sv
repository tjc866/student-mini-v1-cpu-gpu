// SPDX-License-Identifier: Apache-2.0
// Convert signed Q10.22 to INT8 using a positive normal FP32 divisor.
// Division is RNE ties-to-even, followed by signed INT8 saturation.
//
// 时序优化：INT8 结果意味着商最多 7 位（0..127）。
// 先判溢出（numerator >= significand<<7 → 饱和），再只做 7 级恢复除法，
// 而不是原来的 81 位组合除法（81 级）。语义与原实现逐位一致。
module q22_requantize_int8 (
  input  logic signed [47:0] value_q22_i,
  input  logic        [31:0] scale_i,
  output logic signed  [7:0] value_i8_o,
  output logic               invalid_scale_o
);
  logic [7:0]  exponent;
  logic [23:0] significand;
  logic [47:0] magnitude;
  logic [80:0] numerator;
  logic        overflow;
  logic [30:0] rem;
  logic [6:0]  q;
  logic [30:0] d;
  logic [7:0]  rounded;
  logic [31:0] rem2;
  integer shift;

  always_comb begin
    exponent = scale_i[30:23];
    significand = {1'b1, scale_i[22:0]};
    invalid_scale_o = scale_i[31] || exponent == 0 || exponent == 8'hff ||
                      (scale_i < 32'h37800000) || (scale_i > 32'h47800000);
    magnitude = value_q22_i[47] ? (~value_q22_i + 1'b1) : value_q22_i;
    numerator = '0;
    overflow = 1'b0;
    rem = '0;
    q = '0;
    rounded = '0;
    rem2 = '0;
    d = '0;
    shift = 128 - {24'd0, exponent};
    value_i8_o = '0;
    if (!invalid_scale_o) begin
      if (shift >= 0) numerator = {33'd0, magnitude} << shift;
      else            numerator = {33'd0, magnitude} >> (-shift);

      // 商 >= 128 ⟺ numerator >= significand << 7
      overflow = (numerator[80:31] != 50'd0) ||
                 (numerator[30:0] >= ({24'd0, significand} << 7));

      // 7 级恢复除法：商只有 7 位（0..127）
      rem = numerator[30:0];
      for (int i = 6; i >= 0; i = i - 1) begin
        d = {7'd0, significand} << i;
        if (rem >= d) begin
          rem = rem - d;
          q[i] = 1'b1;
        end
      end

      // RNE ties-to-even：rem < significand
      rem2 = {1'b0, rem} << 1;
      rounded = {1'b0, q} +
                ((rem2 > {8'd0, significand}) ||
                 ((rem2 == {8'd0, significand}) && q[0]));

      if (!value_q22_i[47]) begin
        if (overflow || rounded > 8'd127) value_i8_o = 8'sd127;
        else value_i8_o = $signed(rounded[7:0]);
      end else begin
        if (overflow || rounded >= 8'd128) value_i8_o = -8'sd128;
        else value_i8_o = -$signed(rounded[7:0]);
      end
    end
  end
endmodule
