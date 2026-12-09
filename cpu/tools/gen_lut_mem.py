#!/usr/bin/env python3
"""从 software/include/numeric_luts.h 重新生成 RTL 需要的两个 ROM 初始化文件。

交付包缺少 shared/rtl/exp_q15_q6.mem 与 shared/rtl/silu_q11_q6.mem，但同一份
查表数据完整地保存在 C 头文件里（它是 RTL 与软件的共同来源）。本脚本把两个
数组解析出来，按 $readmemh 要求的格式写回：

    exp_q15_q6.mem    1025 个 16 位无符号值（Q1.15）
    silu_q11_q6.mem   2049 个 16 位有符号值（Q5.11，写补码）

用法：
    python3 cpu/tools/gen_lut_mem.py            # 写入 sources/shared/rtl/
    python3 cpu/tools/gen_lut_mem.py --check    # 只校验，不写文件
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # .../student-mini-v1-cpu-gpu
HEADER = ROOT / "sources" / "software" / "include" / "numeric_luts.h"
OUT_DIR = ROOT / "sources" / "shared" / "rtl"

TARGETS = {
    "course_exp_q15_q6_lut": ("exp_q15_q6.mem", 1025, False),
    "course_silu_q11_q6_lut": ("silu_q11_q6.mem", 2049, True),
}


def parse_array(text, name):
    match = re.search(r"%s\[\d+\]\s*=\s*\{(.*?)\}" % re.escape(name), text, re.S)
    if not match:
        raise SystemExit("找不到数组 %s" % name)
    body = match.group(1)
    values = []
    for token in body.replace("\n", " ").split(","):
        token = token.strip().rstrip("uUlL")
        if not token:
            continue
        values.append(int(token))
    return values


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    text = HEADER.read_text(encoding="utf-8")
    bad = 0
    for name, (filename, count, signed) in TARGETS.items():
        values = parse_array(text, name)
        if len(values) != count:
            print("FAIL %s: 期望 %d 项，实际 %d 项" % (name, count, len(values)))
            bad += 1
            continue
        if signed:
            for v in values:
                if not -32768 <= v <= 32767:
                    print("FAIL %s: %d 超出 int16 范围" % (name, v))
                    bad += 1
                    break
        lines = [("%04x" % (v & 0xFFFF)) for v in values]
        target = OUT_DIR / filename
        if args.check:
            if not target.exists():
                print("MISSING %s" % target)
                bad += 1
            else:
                existing = [ln.strip() for ln in target.read_text().split() if ln.strip()]
                ok = existing == lines
                print("%s %s (%d 项)" % ("OK  " if ok else "DIFF", filename, len(lines)))
                bad += 0 if ok else 1
        else:
            target.write_text("\n".join(lines) + "\n", encoding="ascii")
            print("wrote %s (%d 项, %d 字节)" % (target, len(lines), target.stat().st_size))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
