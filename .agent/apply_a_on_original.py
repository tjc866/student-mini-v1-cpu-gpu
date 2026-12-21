from pathlib import Path
import subprocess
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
VX = ROOT + '/sources/third_party/src/vortex'

# 1) 恢复流水 lane（ecd7053 版，无 en_i）
lan = subprocess.run(['git', 'show', 'ecd7053:gpu/rtl/w8a8_lane.sv'],
                     cwd=ROOT, capture_output=True, text=True).stdout
assert 'int32_scale_to_q5_11_pipe' in lan
Path(ROOT + '/gpu/rtl/w8a8_lane.sv').write_text(lan)
Path(VX + '/hw/rtl/core/w8a8_lane.sv').write_text(lan)
print('pipelined lane restored')

# 2) VX_alu_muldiv: 在原版基础上加 is_w8a8_d / mul_result_final / LATENCY(19) / in_valid 加 ready
p = Path(VX + '/hw/rtl/core/VX_alu_muldiv.sv')
t = p.read_text()
if 'is_w8a8_d' not in t:
    old_blk = """`ifdef VX_CFG_EXT_W8A8_ENABLE
    for (genvar i = 0; i < NUM_LANES; ++i) begin : g_w8a8_lane
        w8a8_lane #(
            .LATENCY (1)
        ) lane (
            .clk_i        (clk),
            .rst_ni       (~reset),
            .in_valid_i   (execute_if.valid && is_w8a8_op),"""
    new_blk = """`ifdef VX_CFG_EXT_W8A8_ENABLE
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
            .in_valid_i   (execute_if.valid && is_w8a8_op && execute_if.ready),"""
    assert old_blk in t
    t = t.replace(old_blk, new_blk, 1)
    # mul_result_final mux
    t = t.replace("""        .out_status_o ()
        );
    end
`endif

    // can accept new request?""",
"""        .out_status_o ()
        );
    end
    wire [NUM_LANES-1:0][`VX_CFG_XLEN-1:0] mul_result_final;
    for (genvar i = 0; i < NUM_LANES; ++i) begin : g_mul_result_final
        assign mul_result_final[i] = is_w8a8_d ? w8a8_result[i] : mul_result_out[i];
    end
`else
    wire [NUM_LANES-1:0][`VX_CFG_XLEN-1:0] mul_result_final = mul_result_out;
`endif

    // can accept new request?""", 1)
    t = t.replace('{mul_hdr_out, mul_result_out}}),', '{mul_hdr_out, mul_result_final}}),')
    p.write_text(t)
    print('VX_alu_muldiv A applied')
else:
    print('already A')

# 3) LATENCY_IMUL 19
q = Path(VX + '/hw/rtl/VX_platform.vh')
s = q.read_text()
s = s.replace('`define LATENCY_IMUL    3', '`define LATENCY_IMUL    19')
q.write_text(s)
print('LATENCY_IMUL=19')
