module t(input clk, input we, input [3:0] adr, input [7:0] dat_w, output [7:0] dat_r);
  reg [7:0] mem[0:15];
  reg [3:0] adr_r;
  always @(posedge clk) begin
    if (we) mem[adr] <= dat_w;
    adr_r <= adr;
  end
  assign dat_r = mem[adr_r];
endmodule
