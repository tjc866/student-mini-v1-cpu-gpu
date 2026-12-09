#!/usr/bin/env python3
"""把 w8a8_mmio 依赖的三个算术 RTL 加入 LiteX 的源文件列表。

幂等：已经加过就什么也不做。用法：
    python3 cpu/tools/add_w8a8_deps.py
    python3 cpu/tools/add_w8a8_deps.py --check
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOC = ROOT / "sources" / "integration" / "litex" / "soc.py"

ANCHOR = '                sources.append(ROOT / "shared/rtl/w8a8_mmio.sv")'
EXTRA = (
    '\n                for _dep in ("int32_scale_to_q5_11.sv", "fp32_scale_check.sv",'
    '\n                             "q22_requantize_int8.sv"):'
    '\n                    sources.append(ROOT / "shared/rtl" / _dep)'
)


def main():
    check = "--check" in sys.argv
    text = SOC.read_text(encoding="utf-8")
    if "for _dep in (" in text:
        print("已包含三个依赖，跳过")
        return 0
    if ANCHOR not in text:
        print("找不到锚点，soc.py 可能被改过；请人工检查第 1630 行附近")
        return 1
    if check:
        print("尚未添加（需要运行不带 --check 的版本）")
        return 1
    SOC.write_text(text.replace(ANCHOR, ANCHOR + EXTRA, 1), encoding="utf-8")
    print("已追加三个依赖")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
