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
//
// 应答是一拍后给出的（寄存式 ack）。早期版本用组合 ack，在真机上出现
// "读回值随访问序列变化"的现象：同一个寄存器有时读对、有时读到上一拍的残留。
// 寄存地址与写数据再应答，是为了让数据相位与 LiteX 的总线时序对齐。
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

  logic q5_valid;
  int32_scale_to_q5_11_pipe u_q511 (
    .clk_i         (clk_i),
    .rst_ni        (rst_ni),
    .en_i          (1'b1),
    .value_i       (lo_q),
    .scale_i       (scale_q),
    .q5_11_o       (q5_11),
    .scale_valid_o (scale_valid),
    .valid_o       (q5_valid)
  );

  logic i8_valid;
  q22_requantize_int8_pipe u_rq (
    .clk_i           (clk_i),
    .rst_ni          (rst_ni),
    .en_i            (1'b1),
    .value_q22_i     (value48),
    .scale_i         (scale_q),
    .value_i8_o      (i8),
    .invalid_scale_o (invalid_scale),
    .valid_o         (i8_valid)
  );

  // ---- 请求与应答 --------------------------------------------------------
  logic        req;
  logic        ack_q;
  logic        we_q;
  logic [3:0]  adr_q;
  logic [31:0] dat_q;

  assign req   = sel_i && cyc_i && stb_i && !ack_q;
  assign ack_o = ack_q;

  wire wr = ack_q && we_q;

  // ---- 流水线忙标志：寄存器（0..3）被写后，移位寄存器拉高 22 拍 ----
  logic [21:0] pl_sr;
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) pl_sr <= '0;
    else if (wr && adr_q[3:0] <= 4'h3) pl_sr <= {pl_sr[20:0], 1'b1};
    else pl_sr <= {pl_sr[20:0], 1'b0};
  end
  wire pl_busy = |pl_sr;
  wire is_res_read = (adr_i[3:0] == 4'h5) && !we_i;

  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      ack_q <= 1'b0;
      we_q  <= 1'b0;
      adr_q <= '0;
      dat_q <= '0;
    end else begin
      ack_q <= req && (!is_res_read || !pl_busy);
      if (req) begin
        we_q  <= we_i;
        adr_q <= adr_i[3:0];
        dat_q <= dat_i;
      end
    end
  end


  // ---- 写 ---------------------------------------------------------------
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      op_q     <= '0;
      lo_q     <= '0;
      hi_q     <= '0;
      scale_q  <= '0;
      result_q <= '0;
      status_q <= 2'd0;
    end else if (wr) begin
      case (adr_q)
        4'h0: op_q    <= dat_q;
        4'h1: lo_q    <= dat_q;
        4'h2: hi_q    <= dat_q;
        4'h3: scale_q <= dat_q;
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

  // ---- 读 ---------------------------------------------------------------
  // 0x14 直接组合计算，不再依赖 go 脉冲：固件因此可以省掉"写 go + 读 status"
  // 两次总线访问。状态编码进返回值的高位哨兵，合法的 Q5.11/INT8 结果不会撞上。
  logic [31:0] r_now;
  always_comb begin
    if (op_q[0]) begin
      r_now = invalid_scale ? 32'h8000_0000 :
              hi_misfit     ? 32'h8000_0001 : {{24{i8[7]}}, i8};
    end else begin
      r_now = !scale_valid ? 32'h8000_0000 : {{16{q5_11[15]}}, q5_11};
    end
  end

  always_comb begin
    case (adr_q)
      4'h0:    dat_o = op_q;
      4'h1:    dat_o = lo_q;
      4'h2:    dat_o = hi_q;
      4'h3:    dat_o = scale_q;
      4'h4:    dat_o = 32'd0;              // go 已弃用，写被忽略
      4'h5:    dat_o = r_now;
      4'h6:    dat_o = {30'd0, status_q};
      default: dat_o = 32'd0;
    endcase
  end
endmodule
