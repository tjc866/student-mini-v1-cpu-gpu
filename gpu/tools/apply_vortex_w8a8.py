#!/usr/bin/env python3
"""把 w8a8 单元接进 Vortex（custom-2 / EXT3 / 0x5B）。幂等。

三处改动：
  1. VX_gpu_pkg.sv   —— 加 INST_M_W8A8 = 4'h8（复用 op_type 里空的 8-15）
  2. VX_decode.sv    —— EXT3 且 funct3==0 时解码成 EX_ALU + ALU_TYPE_MULDIV + INST_M_W8A8
  3. VX_alu_muldiv.sv—— 新增第三条执行路径，并把结果仲裁从 2 路扩到 3 路

还需要：
  - 把 gpu/rtl/w8a8_lane.sv 复制到 hw/rtl/core/
  - 构建时加 -DVX_CFG_EXT_W8A8_ENABLE

用法：
    python3 gpu/tools/apply_vortex_w8a8.py
    python3 gpu/tools/apply_vortex_w8a8.py --check
"""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VX = ROOT / "sources" / "third_party" / "src" / "vortex"
PKG = VX / "hw" / "rtl" / "VX_gpu_pkg.sv"
DEC = VX / "hw" / "rtl" / "core" / "VX_decode.sv"
MUL = VX / "hw" / "rtl" / "core" / "VX_alu_muldiv.sv"
LANE_SRC = ROOT / "gpu" / "rtl" / "w8a8_lane.sv"
LANE_DST = VX / "hw" / "rtl" / "core" / "w8a8_lane.sv"


def sub_once(text, old, new, what):
    if new.strip().splitlines()[0].strip() and new in text:
        return text, False
    if old not in text:
        raise SystemExit("找不到锚点：%s" % what)
    return text.replace(old, new, 1), True


def patch_pkg(text):
    anchor = "    localparam INST_M_REMU =     3'b111;\n"
    add = (
        "    localparam INST_M_REMU =     3'b111;\n"
        "    // 项目扩展：w8a8 量化单元。占用 op_type（4 位）里 INST_M_BITS 之外的 8。\n"
        "    localparam INST_M_W8A8 =     4'h8;\n"
    )
    if "INST_M_W8A8" in text:
        return text, []
    new, _ = sub_once(text, anchor, add, "INST_M_REMU")
    return new, ["INST_M_W8A8"]


def patch_decode(text):
    anchor = "        case (opcode)\n            INST_I: begin\n"
    add = """        case (opcode)
        `ifdef VX_CFG_EXT_W8A8_ENABLE
            INST_EXT3: begin
                if ((funct7 == 7'h00) && (funct3 == 3'h0)) begin
                    ex_type = EX_ALU;
                    op_type = INST_OP_BITS'(INST_M_W8A8);
                    op_args.alu.xtype = ALU_TYPE_MULDIV;
                    op_args.alu.is_w = 0;
                    op_args.alu.use_PC = 0;
                    op_args.alu.use_imm = 0;
                    `USED_IREG (rd);
                    `USED_IREG (rs1);
                    `USED_IREG (rs2);
                end
            end
        `endif
            INST_I: begin
"""
    if "VX_CFG_EXT_W8A8_ENABLE" in text:
        return text, []
    new, _ = sub_once(text, anchor, add, "case (opcode) / INST_I")
    return new, ["EXT3 分支"]


def patch_muldiv(text):
    changed = []

    # (a) 识别新操作
    a_old = "    wire is_mulx_op = inst_m_is_mulx(muldiv_op);\n"
    a_new = (
        "    wire is_mulx_op = inst_m_is_mulx(muldiv_op);\n"
        "    // w8a8 走 op_type 的第 4 位（muldiv 只看低 3 位），所以先于截断判断。\n"
        "    wire is_w8a8_op = (execute_if.data.op_type == INST_OP_BITS'(INST_M_W8A8));\n"
    )
    if "is_w8a8_op" not in text:
        text = sub_once(text, a_old, a_new, "is_mulx_op")[0]
        changed.append("识别")

    # (b) 乘/除路径要排除 w8a8
    b_old = "    wire mul_valid_in = execute_if.valid && is_mulx_op;\n"
    b_new = "    wire mul_valid_in = execute_if.valid && is_mulx_op && !is_w8a8_op;\n"
    if b_new not in text:
        text = sub_once(text, b_old, b_new, "mul_valid_in")[0]
        changed.append("乘路径")

    # (c) 新增执行路径
    c_old = "    // can accept new request?\n    assign execute_if.ready = is_mulx_op ? mul_ready_in : div_ready_in;\n"
    c_new = """    // ---- w8a8 路径（第三条，优先级最低） ------------------------------------
    wire [NUM_LANES-1:0][`VX_CFG_XLEN-1:0] w8a8_result_out;
    alu_header_t w8a8_hdr_out;
    wire w8a8_valid_in = execute_if.valid && is_w8a8_op;
    wire w8a8_ready_in;
    wire w8a8_valid_out;
    wire w8a8_ready_out;

`ifdef VX_CFG_EXT_W8A8_ENABLE
    // 只做 Q5.11：rs1 = 32 位输入值，rs2 = 32 位 FP32 缩放。
    // RQ8 需要 64 位值 + 32 位缩放，两个 32 位源寄存器放不下，仍走软件。
    for (genvar i = 0; i < NUM_LANES; ++i) begin : g_w8a8_lane
        w8a8_lane #(
            .LATENCY (`LATENCY_W8A8)
        ) lane (
            .clk_i        (clk),
            .rst_ni       (~reset),
            .in_valid_i   (w8a8_valid_in && w8a8_ready_in),
            .in_op_i      (2'd0),
            .in_value_i   (64'(execute_if.data.rs1_data[i])),
            .in_scale_i   (execute_if.data.rs2_data[i]),
            .out_valid_o  (),
            .out_result_o (w8a8_result_out[i]),
            .out_status_o ()
        );
    end

    VX_shift_register #(
        .DATAW  (1 + TAG_WIDTH),
        .DEPTH  (`LATENCY_W8A8),
        .RESETW (1)
    ) w8a8_shift_reg (
        .clk      (clk),
        .reset    (reset),
        .enable   (w8a8_ready_in),
        .data_in  ({w8a8_valid_in, execute_if.data.header}),
        .data_out ({w8a8_valid_out, w8a8_hdr_out})
    );

    assign w8a8_ready_in = w8a8_ready_out || ~w8a8_valid_out;
`else
    assign w8a8_valid_out = 1'b0;
    assign w8a8_hdr_out = '0;
    assign w8a8_ready_in = 1'b1;
    for (genvar i = 0; i < NUM_LANES; ++i) begin : g_no_w8a8
        assign w8a8_result_out[i] = '0;
    end
`endif

    // can accept new request?
    assign execute_if.ready = is_w8a8_op ? w8a8_ready_in : (is_mulx_op ? mul_ready_in : div_ready_in);
"""
    if "w8a8_ready_in" not in text:
        text = sub_once(text, c_old, c_new, "execute_if.ready")[0]
        changed.append("执行路径")

    # (d) 仲裁器扩到 3 路
    d_old = """    VX_stream_arb #(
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
                     {mul_hdr_out, mul_result_out}}),"""
    d_new = """    VX_stream_arb #(
        .NUM_INPUTS (3),
        .DATAW (TAG_WIDTH + (NUM_LANES * `VX_CFG_XLEN)),
        .ARBITER ("P"),
        .OUT_BUF (2)
    ) rsp_buf (
        .clk       (clk),
        .reset     (reset),
        .valid_in  ({w8a8_valid_out, div_valid_out, mul_valid_out}),
        .ready_in  ({w8a8_ready_out, div_ready_out, mul_ready_out}),
        .data_in   ({{w8a8_hdr_out, w8a8_result_out},
                     {div_hdr_out, div_result_out},
                     {mul_hdr_out, mul_result_out}}),"""
    if ".NUM_INPUTS (3)" not in text:
        text = sub_once(text, d_old, d_new, "rsp_buf")[0]
        changed.append("仲裁器")

    return text, changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    if not VX.exists():
        raise SystemExit("找不到 Vortex 源码：%s" % VX)

    steps = [
        ("VX_gpu_pkg.sv", PKG, patch_pkg),
        ("VX_decode.sv", DEC, patch_decode),
        ("VX_alu_muldiv.sv", MUL, patch_muldiv),
    ]
    for name, path, fn in steps:
        if args.check:
            has = {"VX_gpu_pkg.sv": "INST_M_W8A8",
                   "VX_decode.sv": "VX_CFG_EXT_W8A8_ENABLE",
                   "VX_alu_muldiv.sv": "w8a8_ready_in"}[name] in path.read_text(encoding="utf-8")
            print("%-20s %s" % (name, "已打补丁" if has else "未打补丁"))
            continue
        text = path.read_text(encoding="utf-8")
        new, changed = fn(text)
        if changed:
            path.write_text(new, encoding="utf-8")
            print("%-20s 已修改：%s" % (name, "、".join(changed)))
        else:
            print("%-20s 跳过" % name)

    if not args.check:
        shutil.copy2(LANE_SRC, LANE_DST)
        print("%-24s 已复制" % "w8a8_lane.sv")
        # 算术模块一并拷进核心目录：lane 依赖它们，verilator 按模块名在 -I 路径里找
        arith = ROOT / "sources" / "shared" / "rtl"
        for name in ("int32_scale_to_q5_11.sv", "fp32_scale_check.sv", "q22_requantize_int8.sv"):
            src = arith / name
            if src.exists():
                shutil.copy2(src, VX / "hw" / "rtl" / "core" / name)
                print("%-24s 已复制" % name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
