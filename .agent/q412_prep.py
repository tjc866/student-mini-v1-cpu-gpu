# -*- coding: utf-8 -*-
# Build the Q4.12 RTL variant + testbench + exact-integer reference for the C.1 "format change" experiment.
import io, re
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
out = ROOT/'cpu/q412_rtl'
out.mkdir(parents=True, exist_ok=True)

src = (ROOT/'sources/shared/rtl/int32_scale_to_q5_11.sv').read_text()
t = src.replace('module int32_scale_to_q5_11 #(', 'module int32_scale_to_q4_12 #(')
t = t.replace('    shift = shift - 139;', '    shift = shift - 138;')
t = t.replace("if (rounded_magnitude >= 96'd32768) q5_11_o = -16'sd32768;",
              "if (rounded_magnitude >= 96'd16384) q5_11_o = -16'sd16384;")
t = t.replace("if (rounded_magnitude >= 96'd32767) q5_11_o = 16'sd32767;",
              "if (rounded_magnitude >= 96'd16383) q5_11_o = 16'sd16383;")
assert t != src
(out/'int32_scale_to_q4_12.sv').write_text(t)
print('q412 rtl written', len(t))

tb = '''`timescale 1ns/1ps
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
        $fwrite(fd, "%0d %0d %08x %016x\\n", i, q, sc, v64);
        checked++;
      end
    end
    $fclose(fd);
    $display("TB_Q4_12 checked=%0d", checked);
    $finish;
  end
endmodule
'''
(out/'tb_q4_12.sv').write_text(tb)
print('tb written')

# exact-integer reference model (same algorithm as the RTL; no float)
P = 1 << 31
def rne_div(num, den):
    q, r = divmod(num, den)
    half = den >> 1
    if r > half or (r == half and (q & 1)):
        q += 1
    return q

def q412_exact(value, scale_bits):
    exp = (scale_bits >> 23) & 0xFF
    sig = 0x800000 | (scale_bits & 0x7FFFFF)
    mag = -value if value < 0 else value
    prod = mag * sig
    shift = exp - 138
    scaled = prod << shift if shift >= 0 else rne_div(prod, 1 << -shift)
    if value < 0:
        return -16384 if scaled >= 16384 else -scaled
    return 16383 if scaled >= 16383 else scaled

rows = []
for ln in (ROOT/'cpu/vectors/w8a8_vectors.txt').read_text().splitlines():
    if not ln or ln.startswith('#'):
        continue
    op, vhex, shex, st, rhex = ln.split()
    if int(op) != 0 or int(st) != 0:
        continue
    v = int(vhex, 16) & 0xffffffff
    if v >= P:
        v -= (1 << 32)
    s = int(shex, 16)
    rows.append((v, s, int(rhex, 16) & 0xffff))
print('op0 st0 rows', len(rows))
exp = [q412_exact(v, s) for v, s, _ in rows]
with open(out/'q412_expected.txt', 'w') as f:
    for i, ((v, s, w), q) in enumerate(zip(rows, exp)):
        f.write('%d %d %08x %016x\n' % (i, q, s, v & 0xffffffff))
print('expected written')
