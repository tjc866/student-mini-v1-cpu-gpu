from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/rtl/core/VX_alu_muldiv.sv')
t = p.read_text()
if 'is_w8a8_d' in t:
    print('already A-patched'); raise SystemExit

# 1) mul_valid_in 恢复：w8a8 走 mul 流水线（保持按序）
old = """    wire mul_valid_in = execute_if.valid && is_mulx_op
`ifdef VX_CFG_EXT_W8A8_ENABLE
                        && !is_w8a8_op
`endif
                        ;
"""
assert old in t
t = t.replace(old, "    wire mul_valid_in = execute_if.valid && is_mulx_op;\n", 1)

# 2) w8a8 块：去掉 3 路 stream 的 header 延迟，改成 is_w8a8 标志延迟 + 末端取 lane 结果
i0 = t.index("`ifdef VX_CFG_EXT_W8A8_ENABLE\n    wire [NUM_LANES-1:0] w8a8_lane_ov;")
i1 = t.index("    // can accept new request?")
new_blk = """`ifdef VX_CFG_EXT_W8A8_ENABLE
    wire is_w8a8_d;
    // w8a8 的标志延迟（与 mul 流水等深）——末端用它把结果换成 lane 的输出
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
    // 末端：w8a8 的结果从这个时刻的 lane 输出取（不是发出时采的值）
    wire [NUM_LANES-1:0][`VX_CFG_XLEN-1:0] mul_result_final;
    for (genvar i = 0; i < NUM_LANES; ++i) begin : g_mul_result_final
        assign mul_result_final[i] = is_w8a8_d ? w8a8_result[i] : mul_result_out[i];
    end
`else
    wire [NUM_LANES-1:0][`VX_CFG_XLEN-1:0] mul_result_final = mul_result_out;
`endif

"""
t = t[:i0] + new_blk + t[i1:]

# 3) execute_if.ready 恢复简单形式
old_ready = """    // can accept new request?
`ifdef VX_CFG_EXT_W8A8_ENABLE
    assign execute_if.ready = is_w8a8_op ? w8a8_ready_out :
                              (is_mulx_op ? mul_ready_in : div_ready_in);
`else
    assign execute_if.ready = is_mulx_op ? mul_ready_in : div_ready_in;
`endif
"""
new_ready = """    // can accept new request?
    assign execute_if.ready = is_mulx_op ? mul_ready_in : div_ready_in;
"""
assert old_ready in t
t = t.replace(old_ready, new_ready, 1)

# 4) rsp_buf 恢复 2 路；mul 数据用 mul_result_final
j0 = t.index("`ifdef VX_CFG_EXT_W8A8_ENABLE\n    VX_stream_arb #(\n        .NUM_INPUTS (3),")
j1 = t.index("\nendmodule")
new_arb = """    VX_stream_arb #(
        .NUM_INPUTS (2),
        .DATAW (TAG_WIDTH + (NUM_LANES * `VX_CFG_XLEN)),
        .ARBITER ("P"),
        .OUT_BUF (2)
    ) rsp_buf (
        .clk       (clk),
        .reset     (reset),
        .valid_in  ({div_valid_out, mul_valid_out}),
        .ready_in  ({div_ready_out, mul_ready_out}),
        .data_in   ({{div_hdr_out, div_result_out},
                     {mul_hdr_out, mul_result_final}}),
        .data_out  (result_if.data),
        .valid_out (result_if.valid),
        .ready_out (result_if.ready),
        `UNUSED_PIN (sel_out)
    );
"""
t = t[:j0] + new_arb + t[j1:]
p.write_text(t)
print('VX_alu_muldiv A-patched')

# 5) LATENCY_IMUL 3 -> 19（所有 branch）
q = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/rtl/VX_platform.vh')
s = q.read_text()
n = s.count('`define LATENCY_IMUL    3')
s = s.replace('`define LATENCY_IMUL    3', '`define LATENCY_IMUL    19')
q.write_text(s)
print('LATENCY_IMUL set to 19 in', n, 'places')
