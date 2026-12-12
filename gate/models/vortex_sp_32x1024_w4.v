// vortex_sp_32x1024_w4 —— OpenRAM 双端口 SRAM 的行为模型
//
// 用途：门级仿真时替代硬宏（包里只有 .lib/.lef，没有 Verilog 模型）。
//
// 结构（从 physical/cpu/top/6_final.v.gz 的实例化端口反推）：
//   写口：csb0(低有效) clk0 addr0[9:0] din0[31:0] wmask0[3:0]
//   读口：csb1(低有效) clk1 addr1[9:0] -> dout1[31:0]
//   容量：1024 字 × 32 位
//
// 语义：read-first（读口在时钟沿采样旧值）。参考实现手册 §5.I 明确指出
//   用 write-first 会产生 948 个"假失败"周期，所以这里必须用 read-first。
//
// wmask0 假定高有效（1 = 写该字节）。若门级结果与 RTL 不一致，
//   优先怀疑这里，把 WMASK_ACTIVE_HIGH 改成 0 再试。
`timescale 1ns/1ps

module vortex_sp_32x1024_w4 #(
    parameter DATA_WIDTH = 32,
    parameter ADDR_WIDTH = 10,
    parameter NUM_WMASKS = 4
) (
    input  wire        csb0,
    input  wire        clk0,
    input  wire [9:0]  addr0,
    input  wire [31:0] din0,
    input  wire [3:0]  wmask0,
    input  wire        csb1,
    input  wire        clk1,
    input  wire [9:0]  addr1,
    output wire [31:0] dout1
);

  localparam WMASK_ACTIVE_HIGH = 1;

  reg [31:0] mem [0:1023];
  reg [31:0] dout1_r;

  integer i;
  initial begin
    for (i = 0; i < 1024; i = i + 1) mem[i] = 32'b0;
    dout1_r = 32'b0;
  end

  // 写口
  always @(posedge clk0) begin
    if (!csb0) begin
      if (WMASK_ACTIVE_HIGH) begin
        if (wmask0[0]) mem[addr0][7:0]   <= din0[7:0];
        if (wmask0[1]) mem[addr0][15:8]  <= din0[15:8];
        if (wmask0[2]) mem[addr0][23:16] <= din0[23:16];
        if (wmask0[3]) mem[addr0][31:24] <= din0[31:24];
      end else begin
        if (!wmask0[0]) mem[addr0][7:0]   <= din0[7:0];
        if (!wmask0[1]) mem[addr0][15:8]  <= din0[15:8];
        if (!wmask0[2]) mem[addr0][23:16] <= din0[23:16];
        if (!wmask0[3]) mem[addr0][31:24] <= din0[31:24];
      end
    end
  end

  // 读口（read-first：与写口同沿时读到旧值）
  always @(posedge clk1) begin
    if (!csb1) dout1_r <= mem[addr1];
  end

  assign dout1 = dout1_r;

endmodule
