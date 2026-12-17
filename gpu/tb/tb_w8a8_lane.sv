// GPU 单线程单元的 testbench：用本目录向量目录下的 4741 条金标向量。
//
// 向量文件是 gpu/vectors/tb_vec.hex（128 位一行）：
//   [127:64] value  [63:32] scale  [31:28] op  [27:24] status  [23:0] result
//
// 单元是流式的：每拍送一个操作，LATENCY 拍后出结果。这里连续灌入全部向量，
// 按输出顺序与向量逐条比对。
`timescale 1ns/1ps

module tb_w8a8_lane;
  localparam int N = 4741;   // 与 gpu/vectors/tb_vec.hex 的行数一致
  localparam int LATENCY = 19;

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
    .en_i        (1'b1),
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
  logic [1:0]  got_st  [0:N];

  always @(posedge clk) begin
    if (rst_n && out_valid && ncap <= N) begin
      got_res[ncap] <= out_result;
      got_st[ncap]  <= out_status;
      ncap          <= ncap + 1;
    end
  end

  initial begin
    $readmemh("gpu/vectors/tb_vec.hex", vec);
    in_valid = 1'b0; in_op = '0; in_value = '0; in_scale = '0;

    repeat (4) @(negedge clk);
    rst_n = 1'b1;
    repeat (2) @(negedge clk);

    // 连续灌入
    for (int i = 0; i < N; i++) begin
      in_valid = 1'b1;
      in_op    = {1'b0, vec[i][28]};   // op 只有 0/1，避免 4 位赋 2 位的位宽警告
      in_value = vec[i][127:64];
      in_scale = vec[i][63:32];
      @(negedge clk);
    end
    in_valid = 1'b0;
    in_op    = '0; in_value = '0; in_scale = '0;

    // 冲刷流水线
    repeat (LATENCY + 4) @(negedge clk);

    begin
      int mism = 0, checked = 0;
      for (int i = 0; i < N && i < ncap; i++) begin
        logic [23:0] want;
        logic [1:0]  want_st;
        logic signed [3:0] st;
        want    = vec[i][23:0];
        st      = vec[i][27:24];
        want_st = (st == 4'sd0) ? 2'd0 : (st == -4'sd2 ? 2'd1 : 2'd2);
        checked++;
        if (got_st[i] !== want_st) begin
          mism++;
          if (mism <= 20)
            $display("MISMATCH #%0d op=%0d status hw=%0d want=%0d", i, vec[i][31:28], got_st[i], want_st);
        end else if (want_st == 2'd0) begin
          if (vec[i][31:28] == 4'd1) begin
            if (got_res[i][7:0] !== want[7:0]) begin
              mism++;
              if (mism <= 20)
                $display("MISMATCH #%0d op=1 hw=0x%02h want=0x%02h", i, got_res[i][7:0], want[7:0]);
            end
          end else begin
            if (got_res[i][15:0] !== want[15:0]) begin
              mism++;
              if (mism <= 20)
                $display("MISMATCH #%0d op=0 hw=0x%04h want=0x%04h", i, got_res[i][15:0], want[15:0]);
            end
          end
        end
      end
      $display("%0d vectors, %0d checked, %0d mismatches", N, checked, mism);
      if (mism != 0) $fatal(1, "FAIL");
      $display("PASS - w8a8_lane matches the golden vectors");
    end
    $finish;
  end
endmodule
