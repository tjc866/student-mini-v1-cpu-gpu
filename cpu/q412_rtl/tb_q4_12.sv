`timescale 1ns/1ps
// C.1 format-change experiment: Q5.11 -> Q4.12 at RTL level.
// Same 4741-vector file as cpu/rtl/tb_w8a8.sv; dumps the Q4.12 result for every op=0/st=0 row.
module tb_q4_12;
  localparam int N = 4741;
  logic [127:0] vec [0:N-1];
  logic signed [31:0] value;
  logic        [31:0] scale;
  logic signed [15:0] q;
  logic               valid;
  int fd, checked;

  int32_scale_to_q4_12 u_q412 (
    .value_i       (value),
    .scale_i       (scale),
    .q5_11_o       (q),
    .scale_valid_o (valid)
  );

  initial begin
    checked = 0;
    $readmemh("cpu/vectors/tb_vec.hex", vec);
    fd = $fopen("cpu/q412_rtl/q412_rtl_out.txt", "w");
    for (int i = 0; i < N; i++) begin
      logic [63:0] v64;
      logic [31:0] sc;
      logic [3:0]  op;
      logic signed [3:0] st;
      v64 = vec[i][127:64];
      sc  = vec[i][63:32];
      op  = vec[i][31:28];
      st  = vec[i][27:24];
      if (op == 4'd0 && st == 4'sd0) begin
        value = v64[31:0];
        scale = sc;
        #1;
        $fwrite(fd, "%0d %0d %08x %016x\n", i, q, sc, v64);
        checked++;
      end
    end
    $fclose(fd);
    $display("TB_Q4_12 checked=%0d", checked);
    $finish;
  end
endmodule
