#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
VX=$ROOT/sources/third_party/src/vortex
RTL=$ROOT/sources/shared/rtl
export PATH="$HOME/tools/riscv32-gnu-toolchain/bin:$HOME/tools/llvm-vortex/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/tools/riscv32-gnu-toolchain/lib:$HOME/tools/llvm-vortex/lib:${LD_LIBRARY_PATH:-}"

# 1) 恢复 A 方案（vortex 仓库 1579c10 = A 方案 + LATENCY_IMUL=19）
git -C "$VX" show 1579c10:hw/rtl/core/VX_alu_muldiv.sv > "$VX/hw/rtl/core/VX_alu_muldiv.sv"
git -C "$VX" show 1579c10:hw/rtl/core/w8a8_lane.sv > "$VX/hw/rtl/core/w8a8_lane.sv"
git -C "$VX" show 1579c10:hw/rtl/VX_platform.vh > "$VX/hw/rtl/VX_platform.vh"
git -C "$VX" show 1579c10:hw/rtl/core/int32_scale_to_q5_11_pipe.sv > "$VX/hw/rtl/core/int32_scale_to_q5_11_pipe.sv"
git -C "$VX" show 1579c10:hw/rtl/core/q22_requantize_int8_pipe.sv > "$VX/hw/rtl/core/q22_requantize_int8_pipe.sv"
git -C "$ROOT" show ecd7053:gpu/rtl/w8a8_lane.sv > "$ROOT/gpu/rtl/w8a8_lane.sv"
git -C "$ROOT" show ecd7053:sources/shared/rtl/int32_scale_to_q5_11_pipe.sv > "$RTL/int32_scale_to_q5_11_pipe.sv"
git -C "$ROOT" show ecd7053:sources/shared/rtl/q22_requantize_int8_pipe.sv > "$RTL/q22_requantize_int8_pipe.sv"
git -C "$ROOT" show ecd7053:sources/shared/rtl/w8a8_mmio.sv > "$RTL/w8a8_mmio.sv"
echo "A state restored"

# 2) 重新加 en_i（pipes / mmio tie1 / lane / vortex lane 实例）
python3 - <<'PY'
from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
# q511 pipe
p = Path(ROOT + '/sources/shared/rtl/int32_scale_to_q5_11_pipe.sv')
t = p.read_text()
if 'en_i' not in t:
    t = t.replace("  input  logic                clk_i,\n  input  logic                rst_ni,\n  input  logic signed [31:0]  value_i,",
                  "  input  logic                clk_i,\n  input  logic                rst_ni,\n  input  logic                en_i,\n  input  logic signed [31:0]  value_i,")
    t = t.replace("    end else begin\n      // S0\n      v_q[0] <= 1'b1;",
                  "    end else if (en_i) begin\n      // S0\n      v_q[0] <= 1'b1;")
    p.write_text(t); print('q511 en_i')
# q22 pipe
p = Path(ROOT + '/sources/shared/rtl/q22_requantize_int8_pipe.sv')
t = p.read_text()
if 'en_i' not in t:
    t = t.replace("  input  logic        clk_i,\n  input  logic        rst_ni,\n  input  logic signed [47:0] value_q22_i,",
                  "  input  logic        clk_i,\n  input  logic        rst_ni,\n  input  logic        en_i,\n  input  logic signed [47:0] value_q22_i,")
    t = t.replace("    end else begin\n      // S0\n      val_q   <= value_q22_i;",
                  "    end else if (en_i) begin\n      // S0\n      val_q   <= value_q22_i;")
    p.write_text(t); print('q22 en_i')
# mmio tie 1
p = Path(ROOT + '/sources/shared/rtl/w8a8_mmio.sv')
t = p.read_text()
if 'en_i' not in t:
    t = t.replace("  int32_scale_to_q5_11_pipe u_q511 (\n    .clk_i         (clk_i),\n    .rst_ni        (rst_ni),",
                  "  int32_scale_to_q5_11_pipe u_q511 (\n    .clk_i         (clk_i),\n    .rst_ni        (rst_ni),\n    .en_i          (1'b1),")
    t = t.replace("  q22_requantize_int8_pipe u_rq (\n    .clk_i           (clk_i),\n    .rst_ni          (rst_ni),",
                  "  q22_requantize_int8_pipe u_rq (\n    .clk_i           (clk_i),\n    .rst_ni          (rst_ni),\n    .en_i            (1'b1),")
    p.write_text(t); print('mmio en_i=1')
# lane
p = Path(ROOT + '/gpu/rtl/w8a8_lane.sv')
t = p.read_text()
if 'en_i' not in t:
    t = t.replace("  input  logic        clk_i,\n  input  logic        rst_ni,\n  // 输入侧",
                  "  input  logic        clk_i,\n  input  logic        rst_ni,\n  input  logic        en_i,\n  // 输入侧")
    t = t.replace("  int32_scale_to_q5_11_pipe u_q511 (\n    .clk_i       (clk_i),\n    .rst_ni      (rst_ni),",
                  "  int32_scale_to_q5_11_pipe u_q511 (\n    .clk_i       (clk_i),\n    .rst_ni      (rst_ni),\n    .en_i        (en_i),")
    t = t.replace("  q22_requantize_int8_pipe u_rq (\n    .clk_i           (clk_i),\n    .rst_ni          (rst_ni),",
                  "  q22_requantize_int8_pipe u_rq (\n    .clk_i           (clk_i),\n    .rst_ni          (rst_ni),\n    .en_i            (en_i),")
    t = t.replace("  always_ff @(posedge clk_i) begin\n    q5d[0] <= q5_11_w;",
                  "  always_ff @(posedge clk_i) begin\n    if (en_i) begin\n    q5d[0] <= q5_11_w;")
    t = t.replace("      opd[s] <= opd[s-1];\n      hid[s] <= hid[s-1];\n    end\n  end",
                  "      opd[s] <= opd[s-1];\n      hid[s] <= hid[s-1];\n    end\n    end\n  end")
    t = t.replace("  logic vd [0:18];\n  always_ff @(posedge clk_i) begin\n    vd[0] <= in_valid_i;\n    for (int s = 1; s < 19; s++) vd[s] <= vd[s-1];\n  end",
                  "  logic vd [0:18];\n  always_ff @(posedge clk_i) begin\n    if (en_i) begin\n      vd[0] <= in_valid_i;\n      for (int s = 1; s < 19; s++) vd[s] <= vd[s-1];\n    end\n  end")
    p.write_text(t); print('lane en_i')
# vortex: sync copies + lane instantiation en_i=mul_ready_in
import shutil
for s, d in [('sources/shared/rtl/int32_scale_to_q5_11_pipe.sv', 'hw/rtl/core/int32_scale_to_q5_11_pipe.sv'),
             ('sources/shared/rtl/q22_requantize_int8_pipe.sv', 'hw/rtl/core/q22_requantize_int8_pipe.sv'),
             ('gpu/rtl/w8a8_lane.sv', 'hw/rtl/core/w8a8_lane.sv')]:
    shutil.copyfile(ROOT + '/' + s, ROOT + '/sources/third_party/src/vortex/' + d)
p = Path(ROOT + '/sources/third_party/src/vortex/hw/rtl/core/VX_alu_muldiv.sv')
t = p.read_text()
if '.en_i' not in t:
    t = t.replace("        ) lane (\n            .clk_i        (clk),\n            .rst_ni       (~reset),",
                  "        ) lane (\n            .clk_i        (clk),\n            .rst_ni       (~reset),\n            .en_i         (mul_ready_in),")
    p.write_text(t); print('vortex lane en_i')
PY

# 3) 综合 lane + 快速 STA
cd "$ROOT/gate/unit" || exit 1
PDK=$(ls -d "$HOME"/.volare/volare/sky130/versions/*/sky130A | head -1)
LIB=$PDK/libs.ref/sky130_fd_sc_hd/lib/sky130_fd_sc_hd__tt_025C_1v80.lib
cat > /tmp/gl_e1.ys <<EOT
read_verilog -sv $VX/hw/rtl/core/w8a8_lane.sv
read_verilog -sv $VX/hw/rtl/core/fp32_scale_check.sv
read_verilog -sv $VX/hw/rtl/core/int32_scale_to_q5_11_pipe.sv
read_verilog -sv $VX/hw/rtl/core/q22_requantize_int8_pipe.sv
hierarchy -top w8a8_lane
synth -top w8a8_lane -flatten -noabc
dfflibmap -liberty $LIB
abc -liberty $LIB -fast
opt_clean
stat
write_verilog -noattr $ROOT/gate/variants/w8a8_lane_en.v
EOT
timeout 1800 yosys /tmp/gl_e1.ys > $ROOT/gate/logs/gpu-synth-en.log 2>&1
echo "synth rc=$?"
grep -E "Number of cells" $ROOT/gate/logs/gpu-synth-en.log | tail -2
