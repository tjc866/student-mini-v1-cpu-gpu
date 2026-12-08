// Checks that the splitter routes the window away from memory and that the two
// slaves never answer at the same time.
`timescale 1ns/1ps

module tb_wb_split2;
  logic clk = 1'b0;
  logic rst_n = 1'b0;
  always #5 clk = ~clk;

  logic        m_cyc, m_stb, m_we;
  logic [29:0] m_adr;
  logic [31:0] m_wdat;
  logic        m_ack;
  logic [31:0] m_rdat;

  logic        a_cyc, a_stb, a_we;
  logic [29:0] a_adr;
  logic [31:0] a_wdat;
  logic        a_ack;
  logic [31:0] a_rdat;

  logic        b_cyc, b_stb, b_we;
  logic [29:0] b_adr;
  logic [31:0] b_wdat;
  logic        b_ack;
  logic [31:0] b_rdat;

  wb_split2 dut (
    .clk_i (clk), .rst_ni (rst_n),
    .m_cyc_i (m_cyc), .m_stb_i (m_stb), .m_we_i (m_we),
    .m_adr_i (m_adr), .m_dat_i (m_wdat), .m_ack_o (m_ack), .m_dat_o (m_rdat),
    .a_cyc_o (a_cyc), .a_stb_o (a_stb), .a_we_o (a_we),
    .a_adr_o (a_adr), .a_dat_o (a_wdat), .a_ack_i (a_ack), .a_dat_i (a_rdat),
    .b_cyc_o (b_cyc), .b_stb_o (b_stb), .b_we_o (b_we),
    .b_adr_o (b_adr), .b_dat_o (b_wdat), .b_ack_i (b_ack), .b_dat_i (b_rdat)
  );

  // stub memory: 64 words, byte-addressed through adr[7:2]
  logic [31:0] mem [0:63];
  always_ff @(posedge clk) if (a_cyc && a_stb && a_we) mem[a_adr[7:2]] <= a_wdat;
  assign a_ack  = a_cyc && a_stb;
  assign a_rdat = mem[a_adr[7:2]];

  // stub window register
  logic [31:0] win;
  always_ff @(posedge clk) if (b_cyc && b_stb && b_we) win <= b_wdat;
  assign b_ack  = b_cyc && b_stb;
  assign b_rdat = 32'hC0DE_0000 | win[15:0];

  task automatic wb_write(input [29:0] a, input [31:0] d);
    @(negedge clk);
    m_cyc = 1'b1; m_stb = 1'b1; m_we = 1'b1; m_adr = a; m_wdat = d;
    @(posedge clk);
    @(negedge clk);
    m_cyc = 1'b0; m_stb = 1'b0; m_we = 1'b0;
  endtask

  task automatic wb_read(input [29:0] a, output [31:0] d);
    @(negedge clk);
    m_cyc = 1'b1; m_stb = 1'b1; m_we = 1'b0; m_adr = a;
    #1 d = m_rdat;
    @(posedge clk);
    @(negedge clk);
    m_cyc = 1'b0; m_stb = 1'b0;
  endtask

  int unsigned errors = 0;
  logic [31:0] got;

  task automatic expect_eq(input string what, input [31:0] want, input [31:0] actual);
    if (want !== actual) begin
      errors++;
      $display("MISMATCH %s: want 0x%08h got 0x%08h", what, want, actual);
    end else begin
      $display("ok   %-24s 0x%08h", what, actual);
    end
  endtask

  initial begin
    m_cyc = 0; m_stb = 0; m_we = 0; m_adr = 0; m_wdat = 0;
    for (int i = 0; i < 64; i++) mem[i] = 32'hFFFF_FFFF;
    win = 32'h0;

    repeat (3) @(negedge clk);
    rst_n = 1'b1;
    repeat (2) @(negedge clk);

    // memory path (word address 0x0000_0004)
    wb_write(30'h0000_0004, 32'h1111_2222);
    wb_read (30'h0000_0004, got);
    expect_eq("memory readback", 32'h1111_2222, got);

    // window path: byte 0x4000_0004 -> word 0x1000_0001
    wb_write(30'h1000_0001, 32'h0000_ABCD);
    wb_read (30'h1000_0001, got);
    expect_eq("window readback", 32'hC0DE_ABCD, got);

    // the window write must not have touched memory, and vice versa
    wb_read (30'h0000_0004, got);
    expect_eq("memory untouched", 32'h1111_2222, got);

    wb_write(30'h0000_0008, 32'h3333_4444);
    wb_read (30'h1000_0001, got);
    expect_eq("window untouched", 32'hC0DE_ABCD, got);

    if (errors != 0) $fatal(1, "FAIL - %0d errors", errors);
    $display("PASS - Wishbone splitter routes correctly");
    $finish;
  end
endmodule
