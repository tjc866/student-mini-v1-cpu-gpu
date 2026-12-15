// int32_scale_to_q5_11_pipe 向量自检（4741 向量中 op=0 的）。
`timescale 1ns/1ps
module tb_pipe_q511;
  `include "tb_params.svh"
  logic [127:0] vec [0:TB_N-1];
  logic clk = 1'b0;
  always #5 clk = ~clk;
  logic rst_ni = 1'b0;
  logic signed [31:0] v;
  logic [31:0] sc;
  logic signed [15:0] o;
  logic sv, valid;

  int32_scale_to_q5_11_pipe dut (
    .clk_i(clk), .rst_ni(rst_ni),
    .value_i(v), .scale_i(sc),
    .q5_11_o(o), .scale_valid_o(sv), .valid_o(valid));

  int unsigned mismatches = 0, checked = 0;
  initial begin
    $readmemh("vectors/tb_vec.hex", vec);
    v = 0; sc = 0;
    repeat (5) @(posedge clk);
    rst_ni = 1'b1;
    repeat (2) @(posedge clk);
    for (int i = 0; i < TB_N; i++) begin
      logic [63:0] value;
      logic [31:0] scale;
      logic [3:0] op;
      logic signed [3:0] st;
      logic [23:0] want;
      value = vec[i][127:64];
      scale = vec[i][63:32];
      op = vec[i][31:28];
      st = vec[i][27:24];
      want = vec[i][23:0];
      if (op != 4'd0) continue;
      v = value[31:0];
      sc = scale;
      repeat (9) @(posedge clk);
      #1;
      if (st == 4'sd0) begin
        checked++;
        if (sv !== 1'b1 || o !== want[15:0]) begin
          mismatches++;
          if (mismatches < 5) $display("MISMATCH %0d sv=%b o=%0d want=%0d", i, sv, o, want[15:0]);
        end
      end else if (st == -4'sd2) begin
        checked++;
        if (sv !== 1'b0) begin
          mismatches++;
          if (mismatches < 5) $display("MISMATCH %0d st=-2 sv=%b", i, sv);
        end
      end
    end
    $display("q511 pipe: %0d checked, %0d mismatches", checked, mismatches);
    if (mismatches == 0 && checked > 0) $display("PASS - q511 pipe matches golden");
    $finish;
  end
endmodule
