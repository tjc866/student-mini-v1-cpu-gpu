from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/vortex/hw/rtl/core/VX_alu_muldiv.sv')
t = p.read_text()
if 'w8a8_lane_ov' in t:
    print('already patched')
    raise SystemExit

# 1) mul_valid_in: w8a8 不再走 mul 流水线
old = "    wire mul_valid_in = execute_if.valid && is_mulx_op;\n"
new = ("    wire mul_valid_in = execute_if.valid && is_mulx_op\n"
       "`ifdef VX_CFG_EXT_W8A8_ENABLE\n"
       "                        && !is_w8a8_op\n"
       "`endif\n"
       "                        ;\n")
assert old in t
t = t.replace(old, new, 1)

# 2) lane 实例：接 out_valid_o
old_lane = """        w8a8_lane #(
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
        );"""
new_lane = """        w8a8_lane #(
            .LATENCY (19)
        ) lane (
            .clk_i        (clk),
            .rst_ni       (~reset),
            .in_valid_i   (execute_if.valid && is_w8a8_op && execute_if.ready),
            .in_op_i      (2'd0),
            .in_value_i   (64'(execute_if.data.rs1_data[i])),
            .in_scale_i   (execute_if.data.rs2_data[i]),
            .out_valid_o  (w8a8_lane_ov[i]),
            .out_result_o (w8a8_result[i]),
            .out_status_o ()
        );"""
assert old_lane in t
t = t.replace(old_lane, new_lane, 1)

# 3) 在 lane 的 generate 前声明 w8a8_lane_ov 等
old_gen = "`ifdef VX_CFG_EXT_W8A8_ENABLE\n    for (genvar i = 0; i < NUM_LANES; ++i) begin : g_w8a8_lane"
new_gen = """`ifdef VX_CFG_EXT_W8A8_ENABLE
    wire [NUM_LANES-1:0] w8a8_lane_ov;
    wire w8a8_valid_out;
    wire w8a8_ready_out;
    alu_header_t w8a8_hdr_out;

    // header 延迟 19 拍（与 lane 的延迟一致）
    VX_shift_register #(
        .DATAW  (TAG_WIDTH),
        .DEPTH  (19),
        .RESETW (1)
    ) w8a8_hdr_sr (
        .clk      (clk),
        .reset    (reset),
        .enable   (1'b1),
        .data_in  (execute_if.data.header),
        .data_out (w8a8_hdr_out)
    );
    assign w8a8_valid_out = w8a8_lane_ov[0];

    for (genvar i = 0; i < NUM_LANES; ++i) begin : g_w8a8_lane"""
assert old_gen in t
t = t.replace(old_gen, new_gen, 1)

# 4) execute_if.ready 与 rsp_buf（3 路）
old_ready = "    // can accept new request?\n    assign execute_if.ready = is_mulx_op ? mul_ready_in : div_ready_in;\n"
new_ready = """    // can accept new request?
`ifdef VX_CFG_EXT_W8A8_ENABLE
    assign execute_if.ready = is_w8a8_op ? w8a8_ready_out :
                              (is_mulx_op ? mul_ready_in : div_ready_in);
`else
    assign execute_if.ready = is_mulx_op ? mul_ready_in : div_ready_in;
`endif
"""
assert old_ready in t
t = t.replace(old_ready, new_ready, 1)

old_arb = """    VX_stream_arb #(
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
                     {mul_hdr_out, mul_result_out}}),
        .data_out  (result_if.data),
        .valid_out (result_if.valid),
        .ready_out (result_if.ready),
        `UNUSED_PIN (sel_out)
    );"""
new_arb = """`ifdef VX_CFG_EXT_W8A8_ENABLE
    VX_stream_arb #(
        .NUM_INPUTS (3),
        .DATAW (TAG_WIDTH + (NUM_LANES * `VX_CFG_XLEN)),
        .ARBITER ("P"),
        .OUT_BUF (2)
    ) rsp_buf (
        .clk       (clk),
        .reset     (reset),
        .valid_in  ({div_valid_out, mul_valid_out, w8a8_valid_out}),
        .ready_in  ({div_ready_out, mul_ready_out, w8a8_ready_out}),
        .data_in   ({{div_hdr_out, div_result_out},
                     {mul_hdr_out, mul_result_out},
                     {w8a8_hdr_out, w8a8_result}}),
        .data_out  (result_if.data),
        .valid_out (result_if.valid),
        .ready_out (result_if.ready),
        `UNUSED_PIN (sel_out)
    );
`else
    VX_stream_arb #(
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
                     {mul_hdr_out, mul_result_out}}),
        .data_out  (result_if.data),
        .valid_out (result_if.valid),
        .ready_out (result_if.ready),
        `UNUSED_PIN (sel_out)
    );
`endif"""
assert old_arb in t
t = t.replace(old_arb, new_arb, 1)

p.write_text(t)
print('VX_alu_muldiv.sv patched')
