// Splits the CPU's Wishbone master port into "memory" and "MMIO window".
//
// Address convention of this package: the core's 30-bit Wishbone address is the
// byte address shifted right by 2, so 0x4000_0000 lands in window 6'h10.  The
// window is a parameter so the top and the testbench agree without guessing.
module wb_split2 #(
  parameter logic [5:0] WINDOW = 6'h10
) (
  input  logic        clk_i,
  input  logic        rst_ni,
  // master side (from the CPU)
  input  logic        m_cyc_i,
  input  logic        m_stb_i,
  input  logic        m_we_i,
  input  logic [29:0] m_adr_i,
  input  logic [31:0] m_dat_i,
  output logic        m_ack_o,
  output logic [31:0] m_dat_o,
  // slave A: memory
  output logic        a_cyc_o,
  output logic        a_stb_o,
  output logic        a_we_o,
  output logic [29:0] a_adr_o,
  output logic [31:0] a_dat_o,
  input  logic        a_ack_i,
  input  logic [31:0] a_dat_i,
  // slave B: the w8a8 window
  output logic        b_cyc_o,
  output logic        b_stb_o,
  output logic        b_we_o,
  output logic [29:0] b_adr_o,
  output logic [31:0] b_dat_o,
  input  logic        b_ack_i,
  input  logic [31:0] b_dat_i
);
  logic sel_b;
  assign sel_b = (m_adr_i[29:24] == WINDOW);

  assign a_cyc_o = m_cyc_i && !sel_b;
  assign a_stb_o = m_stb_i && !sel_b;
  assign a_we_o  = m_we_i;
  assign a_adr_o = m_adr_i;
  assign a_dat_o = m_dat_i;

  assign b_cyc_o = m_cyc_i && sel_b;
  assign b_stb_o = m_stb_i && sel_b;
  assign b_we_o  = m_we_i;
  assign b_adr_o = m_adr_i;
  assign b_dat_o = m_dat_i;

  assign m_ack_o = sel_b ? b_ack_i : a_ack_i;
  assign m_dat_o = sel_b ? b_dat_i : a_dat_i;
endmodule
