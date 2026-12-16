// SPDX-License-Identifier: Apache-2.0
// int32_scale_to_q5_11 的流水线版本（v8：饱和 OR/舍入判定 与 加一/饱和 分开）。
//   S0: 符号/幅值/尾数/指数/合法标志
//   S1: 4 个 8×24 部分积
//   S2: 两两相加
//   S3: 56 位乘积
//   S4: 大移位
//   S5: 小移位
//   S6: sat（OR 归约）/ halfb / sticky / q16
//   S7: RNE 加一 + 饱和 -> res
//   S8: 输出寄存
// 延迟 9 拍（valid_o = v_q[8]）。
module int32_scale_to_q5_11_pipe (
  input  logic                clk_i,
  input  logic                rst_ni,
  input  logic                en_i,
  input  logic signed [31:0]  value_i,
  input  logic        [31:0]  scale_i,
  output logic signed [15:0]  q5_11_o,
  output logic                scale_valid_o,
  output logic                valid_o
);
  localparam int LAT = 8;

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
  logic [59:0] t1_q  [0:LAT];
  logic [2:0]  lo_q  [0:LAT];
  logic [59:0] shf_q [0:LAT];
  logic        neg_q [0:LAT];
  logic [7:0]  rs_q  [0:LAT];
  logic [55:0] p_q   [0:LAT];
  logic [15:0] q16_q [0:LAT];
  logic        sat_q [0:LAT];
  logic        hb_q  [0:LAT];
  logic        st_q  [0:LAT];
  logic [15:0] res_q [0:LAT];
  logic [31:0] mag_q [0:LAT];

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

  // S4：大移位
  logic [55:0] p4;
  logic [7:0]  shv4;
  logic        neg4;
  logic [7:0]  rs4;
  logic [59:0] t1_4;
  logic [2:0]  lo4;
  always_comb begin
    p4    = prod_q[3];
    shv4  = sh_q[3][7:0];
    neg4  = sh_q[3][8];
    rs4   = 8'd0 - shv4;
    if (!sv_q[3] || z_q[3]) begin
      t1_4 = 60'd0; lo4 = 3'd0;
    end else if (neg4) begin
      t1_4 = {4'd0, p4 >> (rs4 & 8'h18)};
      lo4  = rs4[2:0];
    end else begin
      t1_4 = {4'd0, p4} << (shv4 & 8'h04);
      lo4  = shv4[1:0];
    end
  end

  // S5：小移位
  logic [59:0] shf5;
  always_comb begin
    if (neg_q[4]) shf5 = t1_q[4] >> lo_q[4];
    else          shf5 = t1_q[4] << lo_q[4];
  end

  // S6：sat OR / halfb / sticky / q16
  logic        sat6;
  logic        halfb6, sticky6;
  logic [15:0] q16_6;
  always_comb begin
    sat6    = |shf_q[5][59:16];
    q16_6   = shf_q[5][15:0];
    halfb6  = p_q[5][rs_q[5] - 1'b1];
    sticky6 = |(p_q[5] & ((56'd1 << (rs_q[5] - 1'b1)) - 56'd1));
  end

  // S7：RNE 加一 + 饱和
  logic        rnd7;
  logic [16:0] rounded7;
  logic [15:0] q511_c;
  always_comb begin
    rnd7 = neg_q[6] && hb_q[6] && (st_q[6] || q16_q[6][0]);
    rounded7 = {1'b0, q16_q[6]} + rnd7;
    if (!sv_q[6]) q511_c = 16'd0;
    else if (sat_q[6]) q511_c = sign_q[6] ? -16'sd32768 : 16'sd32767;
    else if (sign_q[6]) begin
      if (rounded7 >= 17'd32768) q511_c = -16'sd32768;
      else q511_c = -$signed(rounded7[15:0]);
    end else begin
      if (rounded7 >= 17'd32767) q511_c = 16'sd32767;
      else q511_c = $signed(rounded7[15:0]);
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
        t1_q[k] <= '0; lo_q[k] <= '0; shf_q[k] <= '0;
        neg_q[k] <= 1'b0; rs_q[k] <= '0; p_q[k] <= '0;
        q16_q[k] <= '0; sat_q[k] <= 1'b0; hb_q[k] <= 1'b0; st_q[k] <= 1'b0;
        res_q[k] <= '0;
      end
    end else if (en_i) begin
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
      t1_q[4] <= t1_4; lo_q[4] <= lo4; neg_q[4] <= neg4; rs_q[4] <= rs4; p_q[4] <= p4;
      // S5
      v_q[5] <= v_q[4]; sign_q[5] <= sign_q[4]; mag_q[5] <= mag_q[4];
      sig_q[5] <= sig_q[4]; sh_q[5] <= sh_q[4]; sv_q[5] <= sv_q[4]; z_q[5] <= z_q[4];
      t1_q[5] <= t1_q[4]; lo_q[5] <= lo_q[4]; shf_q[5] <= shf5;
      neg_q[5] <= neg_q[4]; rs_q[5] <= rs_q[4]; p_q[5] <= p_q[4];
      // S6
      v_q[6] <= v_q[5]; sign_q[6] <= sign_q[5]; mag_q[6] <= mag_q[5];
      sig_q[6] <= sig_q[5]; sh_q[6] <= sh_q[5]; sv_q[6] <= sv_q[5]; z_q[6] <= z_q[5];
      shf_q[6] <= shf_q[5]; neg_q[6] <= neg_q[5]; rs_q[6] <= rs_q[5]; p_q[6] <= p_q[5];
      q16_q[6] <= q16_6; sat_q[6] <= sat6; hb_q[6] <= halfb6; st_q[6] <= sticky6;
      // S7
      v_q[7] <= v_q[6]; sign_q[7] <= sign_q[6]; mag_q[7] <= mag_q[6];
      sig_q[7] <= sig_q[6]; sh_q[7] <= sh_q[6]; sv_q[7] <= sv_q[6]; z_q[7] <= z_q[6];
      shf_q[7] <= shf_q[6]; neg_q[7] <= neg_q[6]; rs_q[7] <= rs_q[6]; p_q[7] <= p_q[6];
      q16_q[7] <= q16_q[6]; sat_q[7] <= sat_q[6]; hb_q[7] <= hb_q[6]; st_q[7] <= st_q[6];
      res_q[7] <= q511_c;
      // S8
      v_q[8] <= v_q[7]; sign_q[8] <= sign_q[7]; mag_q[8] <= mag_q[7];
      sig_q[8] <= sig_q[7]; sh_q[8] <= sh_q[7]; sv_q[8] <= sv_q[7]; z_q[8] <= z_q[7];
      shf_q[8] <= shf_q[7]; neg_q[8] <= neg_q[7]; rs_q[8] <= rs_q[7]; p_q[8] <= p_q[7];
      q16_q[8] <= q16_q[7]; sat_q[8] <= sat_q[7]; hb_q[8] <= hb_q[7]; st_q[8] <= st_q[7];
      res_q[8] <= res_q[7];
    end
  end

  assign valid_o = v_q[LAT];
  assign scale_valid_o = sv_q[LAT];
  assign q5_11_o = $signed(res_q[LAT]);
endmodule
