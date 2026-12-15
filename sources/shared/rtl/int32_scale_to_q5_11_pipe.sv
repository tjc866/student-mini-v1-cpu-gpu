// SPDX-License-Identifier: Apache-2.0
// int32_scale_to_q5_11 的流水线版本（v4：部分积求和也拆两级）。
//   S0: 符号/幅值/尾数/指数/合法标志
//   S1: 4 个 8×24 部分积
//   S2: 两两相加（s01 = pp0 + pp1<<8, s23 = pp2<<16 + pp3<<24）
//   S3: product = s01 + s23
//   S4: 可变移位 + 商/余/半值
//   S5: RNE 加一 + 饱和 -> 输出
// 延迟 6 拍（valid_o = v_q[5]）。
module int32_scale_to_q5_11_pipe (
  input  logic                clk_i,
  input  logic                rst_ni,
  input  logic signed [31:0]  value_i,
  input  logic        [31:0]  scale_i,
  output logic signed [15:0]  q5_11_o,
  output logic                scale_valid_o,
  output logic                valid_o
);
  localparam int LAT = 5;

  // ---- S0 组合 ----
  logic        sign_s0;
  logic [31:0] mag_s0;
  logic [23:0] sig_s0;
  logic [8:0]  shift_s0;
  logic        sv_s0;
  logic        zero_s0;
  logic        contract_valid;
  fp32_scale_check u_chk (.scale_i(scale_i), .valid_o(contract_valid));
  always_comb begin
    sign_s0  = value_i[31];
    mag_s0   = value_i[31] ? (~value_i + 1'b1) : value_i;
    sig_s0   = {1'b1, scale_i[22:0]};
    shift_s0 = {1'b0, scale_i[30:23]} - 9'd139;
    sv_s0    = contract_valid;
    zero_s0  = (value_i == 32'd0);
  end

  // ---- 流水寄存器 ----
  logic        v_q   [0:LAT];
  logic        sign_q[0:LAT];
  logic [31:0] mag_q [0:LAT];
  logic [23:0] sig_q [0:LAT];
  logic [8:0]  sh_q  [0:LAT];
  logic        sv_q  [0:LAT];
  logic        z_q   [0:LAT];
  logic [31:0] pp0_q [0:LAT];
  logic [31:0] pp1_q [0:LAT];
  logic [31:0] pp2_q [0:LAT];
  logic [31:0] pp3_q [0:LAT];
  logic [55:0] s01_q [0:LAT];
  logic [55:0] s23_q [0:LAT];
  logic [55:0] prod_q[0:LAT];
  logic [95:0] mag3_q[0:LAT];
  logic        rnd_q[0:LAT];
  logic [15:0] res_q [0:LAT];

  // S1：4 个 8×24 部分积
  logic [31:0] pp0_c, pp1_c, pp2_c, pp3_c;
  always_comb begin
    pp0_c = mag_q[0][7:0]   * sig_q[0];
    pp1_c = mag_q[0][15:8]  * sig_q[0];
    pp2_c = mag_q[0][23:16] * sig_q[0];
    pp3_c = mag_q[0][31:24] * sig_q[0];
  end
  // S2：两两求和
  logic [55:0] s01_c, s23_c;
  always_comb begin
    s01_c = {24'd0, pp0_q[1]} + ({24'd0, pp1_q[1]} << 8);
    s23_c = ({24'd0, pp2_q[1]} << 16) + ({24'd0, pp3_q[1]} << 24);
  end
  // S3：最终乘积
  logic [55:0] prod_c;
  always_comb begin
    prod_c = s01_q[2] + s23_q[2];
  end
  // S4：可变移位 / 商余
  logic [95:0] ext3_c, quo3_c, rem3_c, half3_c;
  logic        rnd3_c;
  logic [7:0]  rs3_c;
  always_comb begin
    ext3_c  = {40'd0, prod_q[3]};
    quo3_c  = 96'd0; rem3_c = 96'd0; half3_c = 96'd0;
    rnd3_c  = 1'b0; rs3_c = 8'd0;
    if (sv_q[3] && !z_q[3]) begin
      if (!sh_q[3][8]) begin
        quo3_c = ext3_c << sh_q[3][7:0];
      end else begin
        rs3_c  = 8'd0 - sh_q[3][7:0];
        quo3_c = ext3_c >> rs3_c;
        rem3_c = ext3_c - (quo3_c << rs3_c);
        half3_c = 96'd1 << (rs3_c - 1'b1);
        rnd3_c = (rem3_c > half3_c) || ((rem3_c == half3_c) && quo3_c[0]);
      end
    end
  end
  // S5：加一 + 饱和
  logic [15:0] q511_c;
  logic [95:0] rounded_c;
  always_comb begin
    rounded_c = mag3_q[4] + {95'd0, rnd_q[4]};
    if (!sv_q[4]) q511_c = 16'd0;
    else if (sign_q[4]) begin
      if (rounded_c >= 96'd32768) q511_c = -16'sd32768;
      else q511_c = -$signed(rounded_c[15:0]);
    end else begin
      if (rounded_c >= 96'd32767) q511_c = 16'sd32767;
      else q511_c = $signed(rounded_c[15:0]);
    end
  end

  integer k;
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      for (k = 0; k <= LAT; k = k + 1) begin
        v_q[k] <= 1'b0; sign_q[k] <= 1'b0; mag_q[k] <= '0; sig_q[k] <= '0;
        sh_q[k] <= '0; sv_q[k] <= 1'b0; z_q[k] <= 1'b0;
        pp0_q[k] <= '0; pp1_q[k] <= '0; pp2_q[k] <= '0; pp3_q[k] <= '0;
        s01_q[k] <= '0; s23_q[k] <= '0;
        prod_q[k] <= '0; mag3_q[k] <= '0; rnd_q[k] <= 1'b0; res_q[k] <= '0;
      end
    end else begin
      // S0
      v_q[0] <= 1'b1; sign_q[0] <= sign_s0; mag_q[0] <= mag_s0;
      sig_q[0] <= sig_s0; sh_q[0] <= shift_s0; sv_q[0] <= sv_s0; z_q[0] <= zero_s0;
      // S1
      v_q[1] <= v_q[0]; sign_q[1] <= sign_q[0]; mag_q[1] <= mag_q[0];
      sig_q[1] <= sig_q[0]; sh_q[1] <= sh_q[0]; sv_q[1] <= sv_q[0]; z_q[1] <= z_q[0];
      pp0_q[1] <= pp0_c; pp1_q[1] <= pp1_c; pp2_q[1] <= pp2_c; pp3_q[1] <= pp3_c;
      // S2
      v_q[2] <= v_q[1]; sign_q[2] <= sign_q[1]; mag_q[2] <= mag_q[1];
      sig_q[2] <= sig_q[1]; sh_q[2] <= sh_q[1]; sv_q[2] <= sv_q[1]; z_q[2] <= z_q[1];
      s01_q[2] <= s01_c; s23_q[2] <= s23_c;
      // S3
      v_q[3] <= v_q[2]; sign_q[3] <= sign_q[2]; mag_q[3] <= mag_q[2];
      sig_q[3] <= sig_q[2]; sh_q[3] <= sh_q[2]; sv_q[3] <= sv_q[2]; z_q[3] <= z_q[2];
      prod_q[3] <= prod_c;
      // S4
      v_q[4] <= v_q[3]; sign_q[4] <= sign_q[3]; mag_q[4] <= mag_q[3];
      sig_q[4] <= sig_q[3]; sh_q[4] <= sh_q[3]; sv_q[4] <= sv_q[3]; z_q[4] <= z_q[3];
      prod_q[4] <= prod_q[3];
      mag3_q[4] <= quo3_c;
      rnd_q[4]  <= rnd3_c;
      // S5
      v_q[5] <= v_q[4]; sign_q[5] <= sign_q[4]; mag_q[5] <= mag_q[4];
      sig_q[5] <= sig_q[4]; sh_q[5] <= sh_q[4]; sv_q[5] <= sv_q[4]; z_q[5] <= z_q[4];
      prod_q[5] <= prod_q[4]; mag3_q[5] <= mag3_q[4]; rnd_q[5] <= rnd_q[4];
      res_q[5] <= q511_c;
    end
  end

  assign valid_o = v_q[LAT];
  assign scale_valid_o = sv_q[LAT];
  assign q5_11_o = $signed(res_q[LAT]);
endmodule
