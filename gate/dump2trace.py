#!/usr/bin/env python3
"""ports.dump（40 字段）→ gatesim 轨迹，支持选信号源与短窗口快测。

字段布局：
  0        cycle
  1..7     sim_trace sink_data sink_valid src_ready sink_ready src_data src_valid
  8..17    命令位（master/dfi 混合，见下）
  18,19    address bank
  20..23   rddata[3..0]
  24..27   wrdata[3..0]
  28       wrdata_mask
  29       rddata_valid
  30..39   备选命令位（csr_* / dfi_*）

选项：
  --max-cycle N     只取前 N 个周期（默认全部），用于秒级试错
  --cmd csr|mix     命令位来源（mix=字段 8..17，csr=字段 30..35 补齐）
  --mask-invert     mask 取反
  --reset-active0   asic_reset_i 全程 0
  --reset-cycles N  asic_reset_i 前 N 周期为 1（默认 64）
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

INPUTS = [
    ("asic_reset_i", 1),
    ("build_soc_coursesimsoc_dfi_p0_rddata", 128),
    ("build_soc_coursesimsoc_dfi_p0_rddata_valid", 1),
    ("serial_sink_data", 8),
    ("serial_sink_valid", 1),
    ("serial_source_ready", 1),
]
OUTPUTS = [
    ("build_soc_coursesimsoc_dfi_p0_act_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_cas_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_cke", 1),
    ("build_soc_coursesimsoc_dfi_p0_cs_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_odt", 1),
    ("build_soc_coursesimsoc_dfi_p0_ras_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_rddata_en", 1),
    ("build_soc_coursesimsoc_dfi_p0_reset_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_we_n", 1),
    ("build_soc_coursesimsoc_dfi_p0_wrdata_en", 1),
    ("build_soc_coursesimsoc_dfi_p0_address", 13),
    ("build_soc_coursesimsoc_dfi_p0_bank", 2),
    ("build_soc_coursesimsoc_dfi_p0_wrdata", 128),
    ("build_soc_coursesimsoc_dfi_p0_wrdata_mask", 16),
    ("serial_sink_ready", 1),
    ("serial_source_data", 8),
    ("serial_source_valid", 1),
    ("sim_trace", 1),
]
NFIELDS = 40


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dump")
    ap.add_argument("out")
    ap.add_argument("--reset-cycles", type=int, default=64)
    ap.add_argument("--reset-active0", action="store_true")
    ap.add_argument("--mask-invert", action="store_true")
    ap.add_argument("--cmd", choices=["mix", "csr"], default="mix")
    ap.add_argument("--cmd-invert", type=int, default=0,
                    help="按位取反命令位（bit0=act_n ... bit9=wrdata_en）")
    ap.add_argument("--csn-alt", action="store_true", help="cs_n 用字段 37（dfi_p0_cs_n 原始）")
    ap.add_argument("--mask-reverse", action="store_true", help="mask 16 位位序反转")
    ap.add_argument("--mask-const", type=int, default=-1, help="mask 固定值（调试用）")
    ap.add_argument("--delay", type=int, default=0, help="输出用 N 行之前的值（找寄存器延迟）")
    ap.add_argument("--in-delay", type=int, default=0, help="输入(rddata)延后 N 行取值")
    ap.add_argument("--alt-cek", action="store_true", help="cke/odt 改用 csr_ 列(31/33)")
    ap.add_argument("--reset-const", type=int, default=-1, help="reset_n 固定值")
    ap.add_argument("--serial-only", action="store_true",
                    help="只比较串口与 sim_trace（网表的 DFI 端口是常量/时钟缓冲，不适合比对）")
    ap.add_argument("--max-cycle", type=int, default=0)
    args = ap.parse_args()

    total_in = sum(w for _, w in INPUTS)
    outs = [p for p in OUTPUTS if p[0] in
            ("serial_sink_ready", "serial_source_data", "serial_source_valid", "sim_trace")] \
           if args.serial_only else OUTPUTS
    total_out = sum(w for _, w in outs)
    lines = [f"L C sys_clk 1", *[f"L I {n} {w}" for n, w in INPUTS],
             *[f"L O {n} {w}" for n, w in outs]]

    last_in = last_out = None
    cycle = 0
    rows = 0
    allrows = []
    with Path(args.dump).open() as f:
        for raw in f:
            q = raw.split()
            if len(q) == NFIELDS:
                allrows.append(q)
    for idx, p in enumerate(allrows):
        if True:
            cycle = int(p[0])
            if args.max_cycle and cycle >= args.max_cycle:
                break
            rows += 1
            sim_trace, sink_data, sink_valid, src_ready = (int(p[i]) for i in (1, 2, 3, 4))
            sink_ready, src_data, src_valid = (int(p[i]) for i in (5, 6, 7))
            cmd = [int(p[i]) for i in range(8, 18)]
            if args.cmd == "csr":
                # 用 csr_* 备选：cas cke cs odt ras we，其余保持
                alt = [int(p[i]) for i in range(30, 40)]
                cmd = [cmd[0], alt[0], alt[1], alt[2], alt[3], alt[4],
                       cmd[6], cmd[7], alt[5], alt[9]]
            act_n, cas_n, cke, cs_n, odt, ras_n, rddata_en, reset_n, we_n, wrdata_en = cmd
            if args.alt_cek:
                cke = int(p[31])
                odt = int(p[33])
            if args.reset_const >= 0:
                reset_n = args.reset_const
            if args.csn_alt:
                cs_n = int(p[37])
            if args.cmd_invert:
                inv = [act_n, cas_n, cke, cs_n, odt, ras_n, rddata_en, reset_n, we_n, wrdata_en]
                inv = [(1 - v) if (args.cmd_invert >> i) & 1 else v for i, v in enumerate(inv)]
                act_n, cas_n, cke, cs_n, odt, ras_n, rddata_en, reset_n, we_n, wrdata_en = inv
            address, bank = int(p[18]), int(p[19])
            src = allrows[idx - args.in_delay] if args.in_delay and idx >= args.in_delay else p
            rddata = (int(src[20], 16) << 96) | (int(src[21], 16) << 64) | (int(src[22], 16) << 32) | int(src[23], 16)
            wrdata = (int(p[24], 16) << 96) | (int(p[25], 16) << 64) | (int(p[26], 16) << 32) | int(p[27], 16)
            wmask = int(p[28], 16)
            if args.mask_const >= 0:
                wmask = args.mask_const
            if args.mask_reverse:
                wmask = int(format(wmask & 0xFFFF, "016b")[::-1], 2)
            if args.mask_invert:
                wmask = (~wmask) & 0xFFFF
            rd_valid = int(p[29])

            rst = 0 if args.reset_active0 else (1 if cycle < args.reset_cycles else 0)

            vin = 0
            for name, w in INPUTS:
                v = {"asic_reset_i": rst,
                     "build_soc_coursesimsoc_dfi_p0_rddata": rddata,
                     "build_soc_coursesimsoc_dfi_p0_rddata_valid": rd_valid,
                     "serial_sink_data": sink_data,
                     "serial_sink_valid": sink_valid,
                     "serial_source_ready": src_ready}[name]
                vin = (vin << w) | (v & ((1 << w) - 1))

            vout = 0
            for name, w in outs:
                v = {"build_soc_coursesimsoc_dfi_p0_act_n": act_n,
                     "build_soc_coursesimsoc_dfi_p0_cas_n": cas_n,
                     "build_soc_coursesimsoc_dfi_p0_cke": cke,
                     "build_soc_coursesimsoc_dfi_p0_cs_n": cs_n,
                     "build_soc_coursesimsoc_dfi_p0_odt": odt,
                     "build_soc_coursesimsoc_dfi_p0_ras_n": ras_n,
                     "build_soc_coursesimsoc_dfi_p0_rddata_en": rddata_en,
                     "build_soc_coursesimsoc_dfi_p0_reset_n": reset_n,
                     "build_soc_coursesimsoc_dfi_p0_we_n": we_n,
                     "build_soc_coursesimsoc_dfi_p0_wrdata_en": wrdata_en,
                     "build_soc_coursesimsoc_dfi_p0_address": address,
                     "build_soc_coursesimsoc_dfi_p0_bank": bank,
                     "build_soc_coursesimsoc_dfi_p0_wrdata": wrdata,
                     "build_soc_coursesimsoc_dfi_p0_wrdata_mask": wmask,
                     "serial_sink_ready": sink_ready,
                     "serial_source_data": src_data,
                     "serial_source_valid": src_valid,
                     "sim_trace": sim_trace}[name]
                vout = (vout << w) | (v & ((1 << w) - 1))

            if vin != last_in:
                lines.append(f"I {cycle} {vin:0{(total_in + 3) // 4}x}")
                last_in = vin
            if vout != last_out:
                lines.append(f"O {cycle + args.delay} {vout:0{(total_out + 3) // 4}x}")
                last_out = vout

    lines.append(f"E {cycle + 1}")
    Path(args.out).write_text("\n".join(lines) + "\n")
    print(f"{args.out}: {rows} 周期，末周期 {cycle}，轨迹 {len(lines)} 行")
    return 0


if __name__ == "__main__":
    sys.exit(main())
