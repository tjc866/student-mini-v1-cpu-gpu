// SPDX-License-Identifier: Apache-2.0
// int32_scale_to_q5_11 的流水线版本（v5：去掉 96 位列操作）。
//   S0: 符号/幅值/尾数/指数/合法标志
//   S1: 4 个 8×24 部分积
//   S2: 两两相加
//   S3: 56 位乘积
//   S4: 移位 + 饱和判定（56 位右移 / 60 位左移）
//   S5: RNE（半位 + sticky）+ 饱和 -> 输出
// 延迟 7 拍（valid_o = v_q[6]）。
module int32_scale_to_q5_11_pipe (
  input  logic                clk_i,
  input  logic                rst_ni,
  input  logic signed [31:0]  value_i,
  input  logic        [31:0]  scale_i,
  output logic signed [15:0]  q5_11_o,
  output logic                scale_valid_o,
  output logic                valid_o
);
  localparam int LAT = 6;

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
  // S4 输出
  logic [15:0] q16_q [0:LAT];
  logic        sat_q [0:LAT];
  logic        neg_q [0:LAT];
  logic [7:0]  rs_q  [0:LAT];
  logic [55:0] p_q   [0:LAT];
  logic [15:0] res_q [0:LAT];

  logic [31:0] pp0_c, pp1_c, pp2_c, pp3_c;
  always_comb begin
    pp0_c = mag_q[0][7:0]   * sig_q[0];
    pp1_c = mag_q[0][15:8]  * sig_q[0];
    pp2_c = mag_q[0][23:16] * sig_q[0];
    pp3_c = mag_q[0][31:24] * sig_q[0];
  end
  logic [55:0] s01_c, s23_c;
  always_comb begin
    s01_c = {24'd0, pp0_q[1]} + ({24'd0, pp1_q[1]} << 8);
    s23_c = ({24'd0, pp2_q[1]} << 16) + ({24'd0, pp3_q[1]} << 24);
  end
  logic [55:0] prod_c;
  always_comb begin
    prod_c = s01_q[2] + s23_q[2];
  end

  // S4 组合：移位 + 饱和判定
  logic [55:0] p4;
  logic [7:0]  shv4;
  logic        neg4;
  logic [7:0]  rs4;
  logic [55:0] shifted_r;
  logic [59:0] shifted_l;
  logic        sat4;
  logic [15:0] q16_4;
  always_comb begin
    p4    = prod_q[3];
    shv4  = sh_q[3][7:0];
    neg4  = sh_q[3][8];
    rs4   = 8'd0 - shv4;
    shifted_r = p4 >> rs4;
    shifted_l = {4'd0, p4} << shv4;
    if (!sv_q[3] || z_q[3]) begin
      sat4 = 1'b0; q16_4 = 16'd0;
    end else if (neg4) begin
      sat4 = (|shifted_r[55:16]);
      q16_4 = shifted_r[15:0];
    end else begin
      sat4 = (|shifted_l[59:16]);
      q16_4 = shifted_l[15:0];
    end
  end

  // S5 组合：RNE + 饱和
  logic        halfb, sticky;
  logic        rnd;
  logic [16:0] rounded;
  logic [15:0] q511_c;
  always_comb begin
    halfb = p_q[4][rs_q[4] - 1'b1];
    sticky = |(p_q[4] & ((56'd1 << (rs_q[4] - 1'b1)) - 56'd1));
    rnd = neg_q[4] && halfb && (sticky || q16_q[4][0]);
    rounded = {1'b0, q16_q[4]} + rnd;
    if (!sv_q[4]) q511_c = 16'd0;
    else if (sat_q[4]) q511_c = sign_q[4] ? -16'sd32768 : 16'sd32767;
    else if (sign_q[4]) begin
      if (rounded >= 17'd32768) q511_c = -16'sd32768;
      else q511_c = -$signed(rounded[15:0]);
    end else begin
      if (rounded >= 17'd32767) q511_c = 16'sd32767;
      else q511_c = $signed(rounded[15:0]);
    end
  end

  integer k;
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      for (k = 0; k <= LAT; k = k + 1) begin
        v_q[k] <= 1'b0; sign_q[k] <= 1'b0; mag_q[k] <= '0; sig_q[k] <= '0;
        sh_q[k] <= '0; sv_q[k] <= 1'b0; z_q[k] <= 1'b0;
        pp0_q[k] <= '0; pp1_q[k] <= '0; pp2_q[k] <= '0; pp3_q[k] <= '0;
        s01_q[k] <= '0; s23_q[k] <= '0; prod_q[k] <= '0;
        q16_q[k] <= '0; sat_q[k] <= 1'b0; neg_q[k] <= 1'b0; rs_q[k] <= '0;
        p_q[k] <= '0; res_q[k] <= '0;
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
      q16_q[4] <= q16_4; sat_q[4] <= sat4;
      neg_q[4] <= neg4; rs_q[4] <= rs4; p_q[4] <= p4;
      // S5
      v_q[5] <= v_q[4]; sign_q[5] <= sign_q[4]; mag_q[5] <= mag_q[4];
      sig_q[5] <= sig_q[4]; sh_q[5] <= sh_q[4]; sv_q[5] <= sv_q[4]; z_q[5] <= z_q[4];
      q16_q[5] <= q16_q[4]; sat_q[5] <= sat_q[4]; neg_q[5] <= neg_q[4];
      p_q[5] <= p_q[4]; rs_q[5] <= rs_q[4];
      res_q[5] <= q511_c;
      // S6（输出）
      v_q[6] <= v_q[5]; sign_q[6] <= sign_q[5]; mag_q[6] <= mag_q[5];
      sig_q[6] <= sig_q[5]; sh_q[6] <= sh_q[5]; sv_q[6] <= sv_q[5]; z_q[6] <= z_q[5];
      q16_q[6] <= q16_q[5]; sat_q[6] <= sat_q[5]; neg_q[6] <= neg_q[5];
      p_q[6] <= p_q[5]; rs_q[6] <= rs_q[5];
      res_q[6] <= res_q[5];
    end
  end

  assign valid_o = v_q[LAT];
  assign scale_valid_o = sv_q[LAT];
  assign q5_11_o = $signed(res_q[LAT]);
endmodule
