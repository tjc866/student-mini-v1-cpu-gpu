// Drives the memory-mapped wrapper exactly the way the firmware will:
// write op / value_lo / value_hi / scale, pulse go, read result and status.
//
// Same 4741 golden vectors as the unit testbench; the 14 rows whose value does
// not fit the 48-bit datapath are skipped here (the C harness owns them).
`timescale 1ns/1ps

module tb_w8a8_mmio;
  `include "tb_params.svh"

  logic [127:0] vec [0:TB_N-1];

  logic        clk = 1'b0;
  logic        rst_n = 1'b0;
  logic        sel, cyc, stb, we;
  logic [29:0] adr;
  logic [31:0] wdat;
  logic        ack;
  logic [31:0] rdat;

  always #5 clk = ~clk;

  w8a8_mmio dut (
    .clk_i  (clk),
    .rst_ni (rst_n),
    .sel_i  (sel),
    .cyc_i  (cyc),
    .stb_i  (stb),
    .we_i   (we),
    .adr_i  (adr),
    .dat_i  (wdat),
    .ack_o  (ack),
    .dat_o  (rdat)
  );

  // 从设备的应答是寄存式（一拍后），所以两个任务都必须等 ack 有效再动作。
  // 早期版本假设组合应答，写完立刻读，改 ack 之后会读到上一拍的残留。
  task automatic wb_write(input [3:0] a, input [31:0] d);
    @(negedge clk);
    sel = 1'b1; cyc = 1'b1; stb = 1'b1; we = 1'b1; adr = {26'd0, a}; wdat = d;
    do @(posedge clk); while (!ack);
    @(negedge clk);
    sel = 1'b0; cyc = 1'b0; stb = 1'b0; we = 1'b0;
  endtask

  task automatic wb_read(input [3:0] a, output [31:0] d);
    @(negedge clk);
    sel = 1'b1; cyc = 1'b1; stb = 1'b1; we = 1'b0; adr = {26'd0, a};
    do @(posedge clk); while (!ack);
    d = rdat;              // 在应答那一拍采样
    @(negedge clk);
    sel = 1'b0; cyc = 1'b0; stb = 1'b0;
  endtask

  int unsigned mismatches = 0;
  int unsigned checked    = 0;
  int unsigned skipped    = 0;

  initial begin
    $readmemh("vectors/tb_vec.hex", vec);
    sel = 0; cyc = 0; stb = 0; we = 0; adr = 0; wdat = 0;

    repeat (4) @(negedge clk);
    rst_n = 1'b1;
    repeat (2) @(negedge clk);

    for (int i = 0; i < TB_N; i++) begin
      logic [63:0] value;
      logic [31:0] scale;
      logic [3:0]  op;
      logic signed [3:0] st;
      logic [23:0] want;
      logic [31:0] res, sts;
      logic        bad;

      value = vec[i][127:64];
      scale = vec[i][63:32];
      op    = vec[i][31:28];
      st    = vec[i][27:24];
      want  = vec[i][23:0];

      if (op == 4'd1 && st == -4'sd3) begin
        skipped++;
        continue;
      end

      wb_write(4'h0, {28'd0, op});
      wb_write(4'h1, value[31:0]);
      wb_write(4'h2, value[63:32]);
      wb_write(4'h3, scale);
      wb_write(4'h4, 32'd1);
      wb_read (4'h5, res);
      wb_read (4'h6, sts);

      checked++;
      bad = 1'b0;
      if (st == 4'sd0) begin
        if (sts[1:0] != 2'd0) bad = 1'b1;
        else if (op == 4'd1) begin if (res[7:0]  !== want[7:0])  bad = 1'b1; end
        else                 begin if (res[15:0] !== want[15:0]) bad = 1'b1; end
      end else if (st == -4'sd2) begin
        if (sts[1:0] != 2'd1) bad = 1'b1;
      end

      if (bad) begin
        mismatches++;
        if (mismatches <= 20)
          $display("MISMATCH #%0d op=%0d value=0x%016h scale=0x%08h st=%0d: hw(result=0x%08h status=%0d) want(%06h)",
                   i, op, value, scale, st, res, sts, want);
      end
    end

    $display("%0d rows, %0d checked, %0d skipped, %0d mismatches", TB_N, checked, skipped, mismatches);
    if (mismatches != 0) $fatal(1, "FAIL");
    $display("PASS - MMIO wrapper matches the golden vectors");
    $finish;
  end
endmodule
