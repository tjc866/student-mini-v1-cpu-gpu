#!/usr/bin/env python3
"""把 w8a8 MMIO 单元接进 LiteX SoC（幂等，可重复执行）。

做五件事：
  1. 把 cpu/rtl/w8a8_mmio.sv 复制到 sources/shared/rtl/
  2. 把固件侧头文件写到 sources/software/include/
  3. 给 student_mini_scalar.c 加 3 行：定义 COURSE_W8A8_MMIO 时走硬件
  4. 给 BIOS Makefile 加一个开关：环境变量 COURSE_W8A8_MMIO=1 时打开上面的宏
  5. 给 soc.py 加 Wishbone 从设备 + 实例化 + 源文件

用法：
    python3 cpu/tools/apply_w8a8.py          # 应用
    python3 cpu/tools/apply_w8a8.py --check  # 只检查是否已应用
"""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "sources"
CPU = ROOT / "cpu"

MARK_SV = "w8a8_mmio"
MARK_SCALAR = "COURSE_W8A8_MMIO"
MARK_MAKE = "-DCOURSE_W8A8_MMIO"
MARK_SOC = "w8a8"


def read(p):
    return p.read_text(encoding="utf-8")


def write(p, text):
    p.write_text(text, encoding="utf-8")


def step_copy_sv():
    dst = SRC / "shared" / "rtl" / "w8a8_mmio.sv"
    src = CPU / "rtl" / "w8a8_mmio.sv"
    if dst.exists() and read(dst) == read(src):
        return "已是副本，跳过"
    shutil.copy2(src, dst)
    return "已复制到 shared/rtl/"


def step_copy_header():
    dst = SRC / "software" / "include" / "w8a8_mmio_promotion.h"
    src = CPU / "fw" / "w8a8_mmio_promotion.h"
    text = read(src).replace(
        '#include "include/operator_scalar.h"',
        '#include "operator_scalar.h"',
    )
    if dst.exists() and read(dst) == text:
        return "已存在，跳过"
    write(dst, text)
    return "已复制到 software/include/（已修正 include 路径）"


def step_patch_callsite():
    p = SRC / "software" / "student_mini_scalar.c"
    text = read(p)
    if MARK_SCALAR in text:
        return "已打过补丁，跳过"
    lines = text.splitlines(keepends=True)
    last_include = max(i for i, ln in enumerate(lines) if ln.lstrip().startswith("#include"))
    block = [
        "\n",
        "/* 本地补丁：定义 COURSE_W8A8_MMIO 时，本文件里的两个换算调用改走内存映射单元。\n",
        "   两个函数的语义、返回码（0 / -2 / -3）与软件实现一致，因此调用方无需改动。 */\n",
        "#ifdef COURSE_W8A8_MMIO\n",
        '#include "include/w8a8_mmio_promotion.h"\n',
        "#define course_int32_scale_to_q5_11 course_w8a8_int32_scale_to_q5_11\n",
        "#define course_q22_requantize_int8 course_w8a8_q22_requantize_int8\n",
        "#endif\n",
    ]
    lines[last_include + 1:last_include + 1] = block
    write(p, "".join(lines))
    return "已插入硬件分支"


def step_patch_makefile():
    p = SRC / "integration" / "litex" / "bios" / "Makefile"
    text = read(p)
    if MARK_MAKE in text:
        return "已打过补丁，跳过"
    anchor = "COURSE_PROMOTION_CANDIDATE ?="
    if anchor not in text:
        raise SystemExit("BIOS Makefile 里找不到锚点 %r" % anchor)
    block = (
        "\n# 本地补丁：由环境变量打开 w8a8 内存映射单元（默认关闭，基线可原样重建）\n"
        "ifeq ($(COURSE_W8A8_MMIO),1)\n"
        "CFLAGS += -DCOURSE_W8A8_MMIO=1\n"
        "endif\n\n"
    )
    write(p, text.replace(anchor, block + anchor, 1))
    return "已加开关"


def step_patch_soc():
    p = SRC / "integration" / "litex" / "soc.py"
    text = read(p)
    changed = []

    # (a) 源文件列表（w8a8_mmio 及其三个算术依赖）
    src_anchor = '            if student_mini_image is not None:\n                sources.append(ROOT / "shared/rtl/student_mini_native_dma_bridge.sv")'
    extra = (
        '\n                sources.append(ROOT / "shared/rtl/w8a8_mmio.sv")'
        '\n                for _dep in ("int32_scale_to_q5_11.sv", "fp32_scale_check.sv",'
        '\n                             "q22_requantize_int8.sv"):'
        '\n                    sources.append(ROOT / "shared/rtl" / _dep)'
    )
    if "int32_scale_to_q5_11.sv" not in text:
        if src_anchor not in text:
            raise SystemExit("soc.py 里找不到源文件列表锚点")
        text = text.replace(src_anchor, src_anchor + extra, 1)
        changed.append("源文件")
    elif 'shared/rtl/w8a8_mmio.sv")' in text and "int32_scale_to_q5_11.sv" not in text:
        changed.append("源文件(部分)")

    # (b) Wishbone 从设备 + 实例化
    inst_anchor = '            self.specials += Instance(\n                "litex_wishbone_csr_bridge",'
    if 'Instance(\n                "w8a8_mmio",' not in text:
        if inst_anchor not in text:
            raise SystemExit("soc.py 里找不到实例化锚点")
        block = '''            # 本地补丁：w8a8 内存映射单元（Q5.11 / RQ8），窗口 0xE100_0000
            self.w8a8_wb = wishbone.Interface(
                data_width=32, address_width=30, addressing="word"
            )
            self.bus.add_slave(
                name="w8a8",
                slave=self.w8a8_wb,
                region=SoCRegion(origin=0xE100_0000, size=0x1000, cached=False),
            )
            self.comb += self.w8a8_wb.err.eq(0)
            self.specials += Instance(
                "w8a8_mmio",
                i_clk_i=self.crg.cd_sys.clk,
                i_rst_ni=~self.crg.cd_sys.rst,
                i_sel_i=1,
                i_cyc_i=self.w8a8_wb.cyc,
                i_stb_i=self.w8a8_wb.stb,
                i_we_i=self.w8a8_wb.we,
                i_adr_i=self.w8a8_wb.adr,
                i_dat_i=self.w8a8_wb.dat_w,
                o_ack_o=self.w8a8_wb.ack,
                o_dat_o=self.w8a8_wb.dat_r,
            )
'''
        text = text.replace(inst_anchor, block + inst_anchor, 1)
        changed.append("实例化")

    if not changed:
        return "已打过补丁，跳过"
    write(p, text)
    return "已加 " + "、".join(changed)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    steps = [
        ("W8A8 RTL", step_copy_sv),
        ("固件头文件", step_copy_header),
        ("调用点", step_patch_callsite),
        ("BIOS Makefile", step_patch_makefile),
        ("soc.py", step_patch_soc),
    ]
    for name, fn in steps:
        if args.check:
            print("%-14s ..." % name)
            continue
        print("%-14s %s" % (name, fn()))

    if args.check:
        text = read(SRC / "integration" / "litex" / "soc.py")
        print("\nsoc.py 是否已含 w8a8:", "w8a8_mmio" in text)
        print("Makefile 是否已含开关:", MARK_MAKE in read(SRC / "integration" / "litex" / "bios" / "Makefile"))
        print("student_mini_scalar.c 是否已打补丁:", MARK_SCALAR in read(SRC / "software" / "student_mini_scalar.c"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
