// Self-checking testbench for the two frozen numeric modules.
//
// It replays the same 4741 vectors the C harness checks, so a green run here
// means the RTL and the firmware's C agree bit-for-bit.
//
//   cd cpu && verilator --binary --timing -Wno-fatal -Ivectors \
//       --top-module tb_w8a8 rtl/tb_w8a8.sv \
//       ../sources/shared/rtl/int32_scale_to_q5_11.sv \
//       ../sources/shared/rtl/fp32_scale_check.sv \
//       ../sources/shared/rtl/q22_requantize_int8.sv -o tb_w8a8
//   ./obj_dir/tb_w8a8
`timescale 1ns/1ps

module tb_w8a8;
  `include "tb_params.svh"

  logic [127:0] vec [0:TB_N-1];

  logic signed [31:0] q511_value;
  logic        [31:0] scale_bits;
  logic signed [15:0] q5_11;
  logic               scale_valid;

  logic signed [47:0] rq_value;
  logic signed  [7:0] i8;
  logic               invalid_scale;

  int unsigned mismatches = 0;
  int unsigned checked    = 0;

  int32_scale_to_q5_11 u_q511 (
    .value_i       (q511_value),
    .scale_i       (scale_bits),
    .q5_11_o       (q5_11),
    .scale_valid_o (scale_valid)
  );

  q22_requantize_int8 u_rq (
    .value_q22_i     (rq_value),
    .scale_i         (scale_bits),
    .value_i8_o      (i8),
    .invalid_scale_o (invalid_scale)
  );

  initial begin
    $readmemh("vectors/tb_vec.hex", vec);

    for (int i = 0; i < TB_N; i++) begin
      logic [63:0] value;
      logic [31:0] scale;
      logic [3:0]  op;
      logic signed [3:0] st;
      logic [23:0] want;
      logic        bad;

      value = vec[i][127:64];
      scale = vec[i][63:32];
      op    = vec[i][31:28];
      st    = vec[i][27:24];
      want  = vec[i][23:0];

      q511_value = value[31:0];
      rq_value   = value[47:0];
      scale_bits = scale;
      #1;

      bad = 1'b0;
      if (op == 4'd0) begin
        if (st == 4'sd0) begin
          checked++;
          if (!scale_valid || q5_11 !== want[15:0]) bad = 1'b1;
        end else if (st == -4'sd2) begin
          checked++;
          if (scale_valid) bad = 1'b1;
        end
      end else if (op == 4'd1) begin
        if (st == 4'sd0) begin
          checked++;
          if (invalid_scale || i8 !== want[7:0]) bad = 1'b1;
        end else if (st == -4'sd2) begin
          checked++;
          if (!invalid_scale) bad = 1'b1;
        end
        // st == -3: value is outside the 48-bit port, the C harness owns that row
      end else begin
        bad = 1'b1;
      end

      if (bad) begin
        mismatches++;
        if (mismatches <= 20)
          $display("MISMATCH #%0d op=%0d value=0x%016h scale=0x%08h st=%0d rtl(q5_11=%0d valid=%0b i8=%0d inv=%0b) want=0x%06h",
                   i, op, value, scale, st, q5_11, scale_valid, i8, invalid_scale, want);
      end
    end

    $display("%0d rows, %0d checked, %0d mismatches", TB_N, checked, mismatches);
    if (mismatches != 0) $fatal(1, "FAIL");
    $display("PASS - RTL matches the golden vectors");
    $finish;
  end
endmodule
