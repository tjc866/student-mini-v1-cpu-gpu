// SPDX-License-Identifier: Apache-2.0
// int32_scale_to_q5_11 的流水线版本。
//   S0: 取符号/幅值/指数/尾数/合法标志
//   S1: 两个 16×24 部分积（各 40 位）
//   S2: 56 位乘积
//   S3: 移位 + RNE + 饱和 -> 输出
// 延迟 4 拍（valid_o）。
module int32_scale_to_q5_11_pipe (
  input  logic                clk_i,
  input  logic                rst_ni,
  input  logic signed [31:0]  value_i,
  input  logic        [31:0]  scale_i,
  output logic signed [15:0]  q5_11_o,
  output logic                scale_valid_o,
  output logic                valid_o
);
  localparam int LAT = 3;   // 输出在 v_q[3]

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
  logic [39:0] plo_q [0:LAT];
  logic [39:0] phi_q [0:LAT];
  logic [55:0] prod_q[0:LAT];
  logic [15:0] res_q [0:LAT];

  // S1 组合：部分积（用 S0 输出）
  logic [39:0] plo_c, phi_c;
  always_comb begin
    plo_c = mag_q[0][15:0]  * sig_q[0];
    phi_c = mag_q[0][31:16] * sig_q[0];
  end
  // S2 组合：56 位乘积
  logic [55:0] prod_c;
  always_comb begin
    prod_c = {16'd0, plo_q[1]} + ({16'd0, phi_q[1]} << 16);
  end
  // S3 组合：移位 + 舍入 + 饱和
  logic [15:0] res_c;
  logic [15:0] q511_c;
  logic [95:0] ext_c, quo_c, rem_c, half_c, roundmag_c;
  integer      rs;
  always_comb begin
    ext_c = {40'd0, prod_q[2]};
    rs = 0;
    q511_c = 16'd0;
    roundmag_c = 96'd0;
    quo_c = 96'd0; rem_c = 96'd0; half_c = 96'd0;
    if (!sv_q[2] || z_q[2]) begin
      roundmag_c = 96'd0;
    end else if (!sh_q[2][8]) begin           // shift >= 0
      roundmag_c = ext_c << sh_q[2][7:0];
    end else begin
      rs = -$signed(sh_q[2]);
      quo_c  = ext_c >> rs;
      rem_c  = ext_c - (quo_c << rs);
      half_c = 96'd1 << (rs - 1);
      roundmag_c = quo_c;
      if ((rem_c > half_c) || ((rem_c == half_c) && quo_c[0]))
        roundmag_c = quo_c + 1'b1;
    end
    if (!sv_q[2]) q511_c = 16'd0;
    else if (sign_q[2]) begin
      if (roundmag_c >= 96'd32768) q511_c = -16'sd32768;
      else q511_c = -$signed(roundmag_c[15:0]);
    end else begin
      if (roundmag_c >= 96'd32767) q511_c = 16'sd32767;
      else q511_c = $signed(roundmag_c[15:0]);
    end
  end

  integer k;
  always_ff @(posedge clk_i or negedge rst_ni) begin
    if (!rst_ni) begin
      for (k = 0; k <= LAT; k = k + 1) begin
        v_q[k] <= 1'b0; sign_q[k] <= 1'b0; mag_q[k] <= '0; sig_q[k] <= '0;
        sh_q[k] <= '0; sv_q[k] <= 1'b0; z_q[k] <= 1'b0;
        plo_q[k] <= '0; phi_q[k] <= '0; prod_q[k] <= '0; res_q[k] <= '0;
      end
    end else begin
      // S0
      v_q[0] <= 1'b1; sign_q[0] <= sign_s0; mag_q[0] <= mag_s0;
      sig_q[0] <= sig_s0; sh_q[0] <= shift_s0; sv_q[0] <= sv_s0; z_q[0] <= zero_s0;
      // S1
      v_q[1] <= v_q[0]; sign_q[1] <= sign_q[0]; mag_q[1] <= mag_q[0];
      sig_q[1] <= sig_q[0]; sh_q[1] <= sh_q[0]; sv_q[1] <= sv_q[0]; z_q[1] <= z_q[0];
      plo_q[1] <= plo_c; phi_q[1] <= phi_c;
      // S2
      v_q[2] <= v_q[1]; sign_q[2] <= sign_q[1]; mag_q[2] <= mag_q[1];
      sig_q[2] <= sig_q[1]; sh_q[2] <= sh_q[1]; sv_q[2] <= sv_q[1]; z_q[2] <= z_q[1];
      prod_q[2] <= prod_c;
      // S3
      v_q[3] <= v_q[2]; sign_q[3] <= sign_q[2]; mag_q[3] <= mag_q[2];
      sig_q[3] <= sig_q[2]; sh_q[3] <= sh_q[2]; sv_q[3] <= sv_q[2]; z_q[3] <= z_q[2];
      prod_q[3] <= prod_q[2];
      res_q[3] <= q511_c;
    end
  end

  assign valid_o = v_q[LAT];
  assign scale_valid_o = sv_q[LAT];
  assign q5_11_o = $signed(res_q[LAT]);
endmodule
