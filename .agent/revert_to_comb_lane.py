from pathlib import Path
import subprocess
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'

# 1) 恢复原始组合 lane（8bb40b3）
old = subprocess.run(['git', 'show', '8bb40b3:gpu/rtl/w8a8_lane.sv'],
                     cwd=ROOT, capture_output=True, text=True).stdout
Path(ROOT + '/gpu/rtl/w8a8_lane.sv').write_text(old)
Path(ROOT + '/sources/third_party/src/vortex/hw/rtl/core/w8a8_lane.sv').write_text(old)
print('comb lane restored')

# 2) VX_alu_muldiv: 去掉 is_w8a8_d/mul_result_final，lane 回 LATENCY(1)/无 ready 门控
p = Path(ROOT + '/sources/third_party/src/vortex/hw/rtl/core/VX_alu_muldiv.sv')
t = p.read_text()
i0 = t.index("`ifdef VX_CFG_EXT_W8A8_ENABLE\n    wire is_w8a8_d;")
i1 = t.index("    // can accept new request?", i0)
orig = """`ifdef VX_CFG_EXT_W8A8_ENABLE
    for (genvar i = 0; i < NUM_LANES; ++i) begin : g_w8a8_lane
        w8a8_lane #(
            .LATENCY (1)
        ) lane (
            .clk_i        (clk),
            .rst_ni       (~reset),
            .in_valid_i   (execute_if.valid && is_w8a8_op),
            .in_op_i      (2'd0),
            .in_value_i   (64'(execute_if.data.rs1_data[i])),
            .in_scale_i   (execute_if.data.rs2_data[i]),
            .out_valid_o  (),
            .out_result_o (w8a8_result[i]),
            .out_status_o ()
        );
    end
`endif

"""
t = t[:i0] + orig + t[i1:]
t = t.replace('{mul_hdr_out, mul_result_final}}),', '{mul_hdr_out, mul_result_out}}),')
p.write_text(t)
print('VX_alu_muldiv back to original w8a8 wiring (LATENCY_IMUL=19 kept)')
