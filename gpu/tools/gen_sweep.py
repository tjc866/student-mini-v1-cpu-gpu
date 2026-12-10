#!/usr/bin/env python3
"""按 2 的整数次幂扫描 scale，生成可复现的小向量集。

金标 4741 条只覆盖了 2^-4 / 2^0 / 2^1 等少数几个指数，2^-5 这类没覆盖到，
于是模块在那些指数上的错误一直没被发现。这个脚本把 [-16, +16] 全部扫一遍。

输出 gpu/vectors/sweep.hex，每行：{value[127:64] 未用, scale[63:32], op=0, expected[15:0]}
格式与 tb_vec.hex 一致，便于复用同一套 testbench 逻辑。
"""
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "vectors" / "sweep.hex"

VALUES = [1000, -1000, 219863, -219863, 12345, -12345, 32767, -32768]


def f2b(x: float) -> int:
    return struct.unpack("<I", struct.pack("<f", x))[0]


def q511(value: int, scale: float) -> int:
    # 与 C 模型一致：Q5.11 带 11 位小数，故 value × scale × 2048；
    # 就近舍入（平局取偶），再饱和到 int16。
    r = round(value * scale * 2048)
    return max(-32768, min(32767, r))


def main():
    rows = []
    for e in range(-16, 17):
        scale = 2.0 ** e
        bits = f2b(scale)
        for v in VALUES:
            want = q511(v, scale)
            rows.append((v, bits, want))

    lines = []
    for v, bits, want in rows:
        # 未知位：value 放高 64 位（这里只用到低 32），scale 在 [63:32]，
        # op=0 在 [31:28]，status=0 在 [27:24]，result 在 [23:0]
        word = ((v & 0xFFFFFFFF) << 64) | (bits << 32) | (0 << 28) | (0 << 24) | (want & 0xFFFF)
        lines.append("%032x" % word)

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("生成 %d 条 -> %s" % (len(lines), OUT))


if __name__ == "__main__":
    main()
