// techmap: memory_libmap cells -> vortex_sp_32x1024_w4 macro instances
// (all three views use one macro; unused bits are zeroed and masked off).

module \$__VOR_1024X32 (
    input  wire        PORT_W_CLK,
    input  wire [9:0]  PORT_W_ADDR,
    input  wire [31:0] PORT_W_WR_DATA,
    input  wire [3:0]  PORT_W_WR_EN,
    input  wire        PORT_R_CLK,
    input  wire        PORT_R_CLK_EN,
    input  wire [9:0]  PORT_R_ADDR,
    output wire [31:0] PORT_R_RD_DATA
);
    vortex_sp_32x1024_w4 u_macro (
        .csb0  (~(|PORT_W_WR_EN)),
        .clk0  (PORT_W_CLK),
        .addr0 (PORT_W_ADDR),
        .din0  (PORT_W_WR_DATA),
        .wmask0(PORT_W_WR_EN),
        .csb1  (~PORT_R_CLK_EN),
        .clk1  (PORT_R_CLK),
        .addr1 (PORT_R_ADDR),
        .dout1 (PORT_R_RD_DATA)
    );
endmodule

module \$__VOR_1024X8 (
    input  wire        PORT_W_CLK,
    input  wire [9:0]  PORT_W_ADDR,
    input  wire [7:0]  PORT_W_WR_DATA,
    input  wire        PORT_W_WR_EN,
    input  wire        PORT_R_CLK,
    input  wire        PORT_R_CLK_EN,
    input  wire [9:0]  PORT_R_ADDR,
    output wire [7:0]  PORT_R_RD_DATA
);
    wire [31:0] dout;
    vortex_sp_32x1024_w4 u_macro (
        .csb0  (~PORT_W_WR_EN),
        .clk0  (PORT_W_CLK),
        .addr0 (PORT_W_ADDR),
        .din0  ({24'b0, PORT_W_WR_DATA}),
        .wmask0({3'b0, PORT_W_WR_EN}),
        .csb1  (~PORT_R_CLK_EN),
        .clk1  (PORT_R_CLK),
        .addr1 (PORT_R_ADDR),
        .dout1 (dout)
    );
    assign PORT_R_RD_DATA = dout[7:0];
endmodule

module \$__VOR_128X22 (
    input  wire        PORT_W_CLK,
    input  wire [6:0]  PORT_W_ADDR,
    input  wire [21:0] PORT_W_WR_DATA,
    input  wire        PORT_W_WR_EN,
    input  wire        PORT_R_CLK,
    input  wire        PORT_R_CLK_EN,
    input  wire [6:0]  PORT_R_ADDR,
    output wire [21:0] PORT_R_RD_DATA
);
    wire [31:0] dout;
    vortex_sp_32x1024_w4 u_macro (
        .csb0  (~PORT_W_WR_EN),
        .clk0  (PORT_W_CLK),
        .addr0 ({3'b0, PORT_W_ADDR}),
        .din0  ({10'b0, PORT_W_WR_DATA}),
        .wmask0({4{PORT_W_WR_EN}}),
        .csb1  (~PORT_R_CLK_EN),
        .clk1  (PORT_R_CLK),
        .addr1 ({3'b0, PORT_R_ADDR}),
        .dout1 (dout)
    );
    assign PORT_R_RD_DATA = dout[21:0];
endmodule
