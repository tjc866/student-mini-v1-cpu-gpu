
module cmp_wrap(clk_i, scale_i, valid_o);
  input clk_i;
  input [31:0] scale_i;
  output valid_o;
  fp32_scale_check u (.scale_i(scale_i), .valid_o(valid_o));
endmodule
