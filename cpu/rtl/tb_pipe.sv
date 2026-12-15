// q22_requantize_int8_pipe 的向量自检（与 tb_w8a8 相同的 4741 向量，只测 op=1）。
//   cd cpu && verilator --binary --timing -Wno-fatal -Ivectors \
//     --top-module tb_pipe rtl/tb_pipe.sv \
//     ../sources/shared/rtl/q22_requantize_int8_pipe.sv -o tb_pipe
`timescale 1ns/1ps
module tb_pipe;
  `include "tb_params.svh"
  logic [127:0] vec [0:TB_N-1];

  logic clk = 1'b0;
  always #5 clk = ~clk;
  logic rst_ni = 1'b0;

  logic signed [47:0] v;
  logic        [31:0] sc;
  logic signed  [7:0] o;
  logic               inv;
  logic               valid;

  q22_requantize_int8_pipe dut (
    .clk_i(clk), .rst_ni(rst_ni),
    .value_q22_i(v), .scale_i(sc),
    .value_i8_o(o), .invalid_scale_o(inv), .valid_o(valid));

  int unsigned mismatches = 0;
  int unsigned checked = 0;
  initial begin
    $readmemh("vectors/tb_vec.hex", vec);
    v = '0; sc = '0;
    repeat (5) @(posedge clk);
    rst_ni = 1'b1;
    repeat (2) @(posedge clk);
    for (int i = 0; i < TB_N; i++) begin
      logic [63:0] value;
      logic [31:0] scale;
      logic [3:0]  op;
      logic signed [3:0] st;
      logic [23:0] want;
      value = vec[i][127:64];
      scale = vec[i][63:32];
      op    = vec[i][31:28];
      st    = vec[i][27:24];
      want  = vec[i][23:0];
      if (op != 4'd1) continue;
      v = value[47:0];
      sc = scale;
      // 等 9 拍（延迟 LAT），再采样一拍的输出
      repeat (19) @(posedge clk);
      #1;
      if (st == 4'sd0) begin
        if (inv !== 1'b0) begin
          mismatches++;
          if (mismatches < 5) $display("MISMATCH %0d st=0 got invalid=1 want=%0d", i, want);
        end else begin
          checked++;
          if (o !== want[7:0]) begin
            mismatches++;
            if (mismatches < 5) $display("MISMATCH %0d got %0d want %0d", i, o, want[7:0]);
          end
        end
      end else if (st == -4'sd2) begin
        checked++;
        if (inv !== 1'b1) begin
          mismatches++;
          if (mismatches < 5) $display("MISMATCH %0d st=-2 got invalid=0", i);
        end
      end
    end
    $display("pipe: %0d checked, %0d mismatches", checked, mismatches);
    if (mismatches == 0 && checked > 0) $display("PASS - pipe matches the golden vectors");
    $finish;
  end
endmodule
