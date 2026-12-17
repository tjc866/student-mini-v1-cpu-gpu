module t2(input clk, input d, output reg q);
  reg r = 1'b1;
  always @(posedge clk) q <= r;
endmodule
