// Memory-mapped wrapper around the two frozen numeric primitives.
//
// A CPU that cannot take a custom instruction can still use the hardware: this
// block is a classic Wishbone slave with the register map fixed in README §6.
// The CPU writes op/value/scale, pulses `go`, and reads result/status.
//
//   0x0 W op       bit0: 0 = Q5.11, 1 = RQ8
//   0x4 W value_lo value[31:0]
//   0x8 W value_hi value[63:32]  (RQ8 uses [47:0]; Q5.11 ignores it)
//   0xC W scale    FP32 bit pattern
//   0x10 W go      write anything to launch; the result is ready next cycle
//   0x14 R result  sign-extended Q5.11 or INT8
//   0x18 R status  0 ok / 1 scale outside contract / 2 value does not fit 48 bits
//
// `sel_i` is produced by the address decoder outside this block, so the same
// module is reusable at any base address and in the testbench.
module w8a8_mmio (
  input  logic        clk_i,
  input  logic        rst_ni,
  input  logic        sel_i,
  input  logic        cyc_i,
  input  logic        stb_i,
  input  logic        we_i,
  input  logic [29:0] adr_i,
  input  logic [31:0] dat_i,
  output logic        ack_o,
  output logic [31:0] dat_o
);
  logic [31:0] op_q, lo_q, hi_q, scale_q;
  logic [31:0] result_q;
  logic [1:0]  status_q;

  logic [47:0] value48;
  logic [15:0] q5_11;
  logic        scale_valid;
  logic [7:0]  i8;
  logic        invalid_scale;
  logic        hi_misfit;

  assign value48 = {hi_q[15:0], lo_q};
  assign hi_misfit = (hi_q[31:16] != {16{hi_q[15]}});

  int32_scale_to_q5_11 u_q511 (
    .value_i       (lo_q),
    .scale_i       (scale_q),
    .q5_11_o       (q5_11),
    .scale_valid_o (scale_valid)
  );

  q22_requantize_int8 u_rq (
    .value_q22_i     (value48),
    .scale_i         (scale_q),
    .value_i8_o      (i8),
    .invalid_scale_o (invalid_scale)
  );

  assign ack_o = sel_i && cyc_i && stb_i;

  wire wr = ack_o && we_i;

  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      op_q     <= '0;
      lo_q     <= '0;
      hi_q     <= '0;
      scale_q  <= '0;
      result_q <= '0;
      status_q <= 2'd0;
    end else if (wr) begin
      case (adr_i[3:0])
        4'h0: op_q    <= dat_i;
        4'h1: lo_q    <= dat_i;
        4'h2: hi_q    <= dat_i;
        4'h3: scale_q <= dat_i;
        4'h4: begin
          if (op_q[0]) begin
            result_q <= {{24{i8[7]}}, i8};
            status_q <= invalid_scale ? 2'd1 : (hi_misfit ? 2'd2 : 2'd0);
          end else begin
            // Q5.11 uses only value_lo; value_hi is don't-care for this opcode.
            result_q <= {{16{q5_11[15]}}, q5_11};
            status_q <= !scale_valid ? 2'd1 : 2'd0;
          end
        end
        default: ;
      endcase
    end
  end

  always_comb begin
    case (adr_i[3:0])
      4'h0:    dat_o = op_q;
      4'h1:    dat_o = lo_q;
      4'h2:    dat_o = hi_q;
      4'h3:    dat_o = scale_q;
      4'h4:    dat_o = 32'd0;              // go is write-only
      4'h5:    dat_o = result_q;
      4'h6:    dat_o = {30'd0, status_q};
      default: dat_o = 32'd0;
    endcase
  end
endmodule
