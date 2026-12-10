// 指数扫描测试：2^-16 .. 2^16 每个指数配 8 个值，共 264 条。
// 复用 tb_w8a8_lane 的驱动方式，但读 gpu/vectors/sweep.hex。
`timescale 1ns/1ps

module tb_sweep;
  localparam int N = 264;
  localparam int LATENCY = 4;

  logic [127:0] vec [0:N-1];

  logic        clk = 1'b0;
  logic        rst_n = 1'b0;
  always #5 clk = ~clk;

  logic        in_valid;
  logic [1:0]  in_op;
  logic [63:0] in_value;
  logic [31:0] in_scale;

  logic        out_valid;
  logic [31:0] out_result;
  logic [1:0]  out_status;

  w8a8_lane #(.LATENCY(LATENCY)) dut (
    .clk_i       (clk),
    .rst_ni      (rst_n),
    .in_valid_i  (in_valid),
    .in_op_i     (in_op),
    .in_value_i  (in_value),
    .in_scale_i  (in_scale),
    .out_valid_o (out_valid),
    .out_result_o(out_result),
    .out_status_o(out_status)
  );

  int ncap = 0;
  logic [31:0] got_res [0:N];

  always @(posedge clk) begin
    if (rst_n && out_valid && ncap <= N) begin
      got_res[ncap] <= out_result;
      ncap          <= ncap + 1;
    end
  end

  initial begin
    $readmemh("gpu/vectors/sweep.hex", vec);
    in_valid = 1'b0; in_op = '0; in_value = '0; in_scale = '0;

    repeat (4) @(negedge clk);
    rst_n = 1'b1;
    repeat (2) @(negedge clk);

    for (int i = 0; i < N; i++) begin
      in_valid = 1'b1;
      in_op    = 2'd0;
      in_value = vec[i][127:64];
      in_scale = vec[i][63:32];
      @(negedge clk);
    end
    in_valid = 1'b0;

    repeat (LATENCY + 4) @(negedge clk);

    begin
      int mism = 0;
      for (int i = 0; i < N && i < ncap; i++) begin
        logic [15:0] want;
        want = vec[i][15:0];
        if (got_res[i][15:0] !== want) begin
          mism++;
          if (mism <= 25)
            $display("MISMATCH #%0d value=%0d scale=0x%08h got=0x%04h want=0x%04h",
                     i, $signed(vec[i][95:64]), vec[i][63:32], got_res[i][15:0], want);
        end
      end
      $display("%0d vectors, %0d mismatches", N, mism);
      if (mism != 0) $fatal(1, "FAIL");
      $display("PASS - exponent sweep");
    end
    $finish;
  end
endmodule
