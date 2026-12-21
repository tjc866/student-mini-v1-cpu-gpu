// Vortex whole-GPU gate-level RAM macro models (behavioral), used as
// gatesim --macro-model for gate/pnr/vortex_ramfull_routed.v.
//
// These are the 5 parameterized VX_sp_ram_asic / VX_dp_ram_asic blackboxes of
// the Vortex synthesis flow ($paramod$... renamed to VX_RAM_A..E).  The
// behavioral reference is hw/rtl/libs/VX_sp_ram.sv / VX_dp_ram.sv with
// OUT_REG=1 and RDW_MODE="R" (read-first, synchronous read), which is what the
// caches, the GPR file and the local memory instantiate.
//
// WRENW is the number of byte/word write-enable slices: DATA_WIDTH/WRENW bits
// per slice.
`timescale 1ns/1ps

module VX_RAM_A #(
    parameter DATA_WIDTH = 64,
    parameter ADDR_WIDTH = 7,
    parameter WRENW = 8
) (
    input  wire                  clk,
    input  wire                  reset,
    input  wire                  read,
    input  wire                  write,
    input  wire [WRENW-1:0]      wren,
    input  wire [ADDR_WIDTH-1:0] addr,
    input  wire [DATA_WIDTH-1:0] wdata,
    output wire [DATA_WIDTH-1:0] rdata
);
    localparam WSELW = DATA_WIDTH / WRENW;
    reg [DATA_WIDTH-1:0] mem [0:(1<<ADDR_WIDTH)-1];
    reg [DATA_WIDTH-1:0] rdata_r;
    integer i, j;
    initial begin
        for (i = 0; i < (1<<ADDR_WIDTH); i = i + 1) mem[i] = {DATA_WIDTH{1'b0}};
        rdata_r = {DATA_WIDTH{1'b0}};
    end
    always @(posedge clk) begin
        if (read) rdata_r <= mem[addr];
        if (write)
            for (j = 0; j < WRENW; j = j + 1)
                if (wren[j]) mem[addr][j*WSELW +: WSELW] <= wdata[j*WSELW +: WSELW];
    end
    assign rdata = rdata_r;
endmodule

module VX_RAM_B #(
    parameter DATA_WIDTH = 128,
    parameter ADDR_WIDTH = 6,
    parameter WRENW = 16
) (
    input  wire                  clk,
    input  wire                  reset,
    input  wire                  read,
    input  wire                  write,
    input  wire [WRENW-1:0]      wren,
    input  wire [ADDR_WIDTH-1:0] raddr,
    input  wire [ADDR_WIDTH-1:0] waddr,
    input  wire [DATA_WIDTH-1:0] wdata,
    output wire [DATA_WIDTH-1:0] rdata
);
    localparam WSELW = DATA_WIDTH / WRENW;
    reg [DATA_WIDTH-1:0] mem [0:(1<<ADDR_WIDTH)-1];
    reg [DATA_WIDTH-1:0] rdata_r;
    integer i, j;
    initial begin
        for (i = 0; i < (1<<ADDR_WIDTH); i = i + 1) mem[i] = {DATA_WIDTH{1'b0}};
        rdata_r = {DATA_WIDTH{1'b0}};
    end
    always @(posedge clk) begin
        if (read) rdata_r <= mem[raddr];
        if (write)
            for (j = 0; j < WRENW; j = j + 1)
                if (wren[j]) mem[waddr][j*WSELW +: WSELW] <= wdata[j*WSELW +: WSELW];
    end
    assign rdata = rdata_r;
endmodule

module VX_RAM_C #(
    parameter DATA_WIDTH = 32,
    parameter ADDR_WIDTH = 10,
    parameter WRENW = 4
) (
    input  wire                  clk,
    input  wire                  reset,
    input  wire                  read,
    input  wire                  write,
    input  wire [WRENW-1:0]      wren,
    input  wire [ADDR_WIDTH-1:0] addr,
    input  wire [DATA_WIDTH-1:0] wdata,
    output wire [DATA_WIDTH-1:0] rdata
);
    localparam WSELW = DATA_WIDTH / WRENW;
    reg [DATA_WIDTH-1:0] mem [0:(1<<ADDR_WIDTH)-1];
    reg [DATA_WIDTH-1:0] rdata_r;
    integer i, j;
    initial begin
        for (i = 0; i < (1<<ADDR_WIDTH); i = i + 1) mem[i] = {DATA_WIDTH{1'b0}};
        rdata_r = {DATA_WIDTH{1'b0}};
    end
    always @(posedge clk) begin
        if (read) rdata_r <= mem[addr];
        if (write)
            for (j = 0; j < WRENW; j = j + 1)
                if (wren[j]) mem[addr][j*WSELW +: WSELW] <= wdata[j*WSELW +: WSELW];
    end
    assign rdata = rdata_r;
endmodule

module VX_RAM_D #(
    parameter DATA_WIDTH = 32,
    parameter ADDR_WIDTH = 8,
    parameter WRENW = 1
) (
    input  wire                  clk,
    input  wire                  reset,
    input  wire                  read,
    input  wire                  write,
    input  wire [WRENW-1:0]      wren,
    input  wire [ADDR_WIDTH-1:0] addr,
    input  wire [DATA_WIDTH-1:0] wdata,
    output wire [DATA_WIDTH-1:0] rdata
);
    localparam WSELW = DATA_WIDTH / WRENW;
    reg [DATA_WIDTH-1:0] mem [0:(1<<ADDR_WIDTH)-1];
    reg [DATA_WIDTH-1:0] rdata_r;
    integer i, j;
    initial begin
        for (i = 0; i < (1<<ADDR_WIDTH); i = i + 1) mem[i] = {DATA_WIDTH{1'b0}};
        rdata_r = {DATA_WIDTH{1'b0}};
    end
    always @(posedge clk) begin
        if (read) rdata_r <= mem[addr];
        if (write)
            for (j = 0; j < WRENW; j = j + 1)
                if (wren[j]) mem[addr][j*WSELW +: WSELW] <= wdata[j*WSELW +: WSELW];
    end
    assign rdata = rdata_r;
endmodule

module VX_RAM_E #(
    parameter DATA_WIDTH = 80,
    parameter ADDR_WIDTH = 6,
    parameter WRENW = 4
) (
    input  wire                  clk,
    input  wire                  reset,
    input  wire                  read,
    input  wire                  write,
    input  wire [WRENW-1:0]      wren,
    input  wire [ADDR_WIDTH-1:0] raddr,
    input  wire [ADDR_WIDTH-1:0] waddr,
    input  wire [DATA_WIDTH-1:0] wdata,
    output wire [DATA_WIDTH-1:0] rdata
);
    localparam WSELW = DATA_WIDTH / WRENW;
    reg [DATA_WIDTH-1:0] mem [0:(1<<ADDR_WIDTH)-1];
    reg [DATA_WIDTH-1:0] rdata_r;
    integer i, j;
    initial begin
        for (i = 0; i < (1<<ADDR_WIDTH); i = i + 1) mem[i] = {DATA_WIDTH{1'b0}};
        rdata_r = {DATA_WIDTH{1'b0}};
    end
    always @(posedge clk) begin
        if (read) rdata_r <= mem[raddr];
        if (write)
            for (j = 0; j < WRENW; j = j + 1)
                if (wren[j]) mem[waddr][j*WSELW +: WSELW] <= wdata[j*WSELW +: WSELW];
    end
    assign rdata = rdata_r;
endmodule
