from pathlib import Path
import subprocess, shutil
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
VX = ROOT + '/sources/third_party/src/vortex'
p = Path(VX + '/hw/rtl/core/VX_alu_muldiv.sv')
t = p.read_text()
if 'is_w8a8_op' in t:
    print('already'); raise SystemExit

# 1) is_w8a8_op + w8a8_result
old = "    wire is_mulx_op = inst_m_is_mulx(muldiv_op);\n    wire is_signed_op = inst_m_signed(muldiv_op);\n"
new = """    wire is_mulx_op = inst_m_is_mulx(muldiv_op);
    // w8a8 复用 MUL 的 op_type（这样操作数收集器会照常取 rs1/rs2），
    // 用 imm20 里的标记区分。早期版本自创 op_type=8，操作数取不到。
    wire is_w8a8_op = (execute_if.data.op_args.alu.imm20 == 16'h05A8);

    // w8a8 的结果线：真正驱动它的是后面的 lane 实例；关闭扩展时恒 0。
`ifdef VX_CFG_EXT_W8A8_ENABLE
    wire [NUM_LANES-1:0][`VX_CFG_XLEN-1:0] w8a8_result;
`else
    wire [NUM_LANES-1:0][`VX_CFG_XLEN-1:0] w8a8_result;
    assign w8a8_result = '0;
`endif
    wire is_signed_op = inst_m_signed(muldiv_op);
"""
assert old in t
t = t.replace(old, new, 1)

# 2) DPI 分支 mul_result_tmp mux
oldm = "        assign mul_result_tmp[i] = is_mulh_in ? mul_resulth :"
newm = "        assign mul_result_tmp[i] = is_w8a8_op ? w8a8_result[i] :\n                                   is_mulh_in ? mul_resulth :"
assert oldm in t
t = t.replace(oldm, newm, 1)

# 3) A 方案：is_w8a8_d + 流水 lane + mul_result_final（插在 "// can accept new request?" 之前）
anchor = "    // can accept new request?"
i = t.index(anchor)
blk = """`ifdef VX_CFG_EXT_W8A8_ENABLE
    wire is_w8a8_d;
    VX_shift_register #(
        .DATAW  (1),
        .DEPTH  (`LATENCY_IMUL),
        .RESETW (1)
    ) w8a8_flag_sr (
        .clk      (clk),
        .reset    (reset),
        .enable   (mul_ready_in),
        .data_in  (is_w8a8_op),
        .data_out (is_w8a8_d)
    );

    for (genvar i = 0; i < NUM_LANES; ++i) begin : g_w8a8_lane
        w8a8_lane #(
            .LATENCY (19)
        ) lane (
            .clk_i        (clk),
            .rst_ni       (~reset),
            .in_valid_i   (execute_if.valid && is_w8a8_op && execute_if.ready),
            .in_op_i      (2'd0),
            .in_value_i   (64'(execute_if.data.rs1_data[i])),
            .in_scale_i   (execute_if.data.rs2_data[i]),
            .out_valid_o  (),
            .out_result_o (w8a8_result[i]),
            .out_status_o ()
        );
    end
    wire [NUM_LANES-1:0][`VX_CFG_XLEN-1:0] mul_result_final;
    for (genvar i = 0; i < NUM_LANES; ++i) begin : g_mul_result_final
        assign mul_result_final[i] = is_w8a8_d ? w8a8_result[i] : mul_result_out[i];
    end
`else
    wire [NUM_LANES-1:0][`VX_CFG_XLEN-1:0] mul_result_final = mul_result_out;
`endif

"""
t = t[:i] + blk + t[i:]

# 4) rsp_buf 用 mul_result_final
t = t.replace('{mul_hdr_out, mul_result_out}}),', '{mul_hdr_out, mul_result_final}}),')
p.write_text(t)
print('VX_alu_muldiv w8a8 integration re-applied (A approach)')

# 5) LATENCY_IMUL=19
q = Path(VX + '/hw/rtl/VX_platform.vh')
s = q.read_text().replace('`define LATENCY_IMUL    3', '`define LATENCY_IMUL    19')
q.write_text(s)
print('LATENCY_IMUL=19')

# 6) 流水 lane + pipes 放进 vortex
lan = subprocess.run(['git', 'show', 'ecd7053:gpu/rtl/w8a8_lane.sv'], cwd=ROOT, capture_output=True, text=True).stdout
assert 'int32_scale_to_q5_11_pipe' in lan
Path(ROOT + '/gpu/rtl/w8a8_lane.sv').write_text(lan)
shutil.copyfile(ROOT + '/gpu/rtl/w8a8_lane.sv', VX + '/hw/rtl/core/w8a8_lane.sv')
print('pipelined lane restored')
