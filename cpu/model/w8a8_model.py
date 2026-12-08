#!/usr/bin/env python3
"""Bit-exact Python model of the two numeric primitives the CPU chain accelerates.

Both functions are ports of the frozen C in sources/software/operator_scalar.c:

    int course_int32_scale_to_q5_11 (int32_t value, float scale, int16_t *result)
    int course_q22_requantize_int8  (int64_t value_q22, float scale, int8_t *result)

Return values are the C status codes:
     0  ok
    -1  null result pointer           (not modelled: the hardware has no null)
    -2  scale outside the contract    (hardware: sentinel / fallback)
    -3  value_q22 outside +/-2^47-1   (hardware: sentinel / fallback)

The model is the golden reference for the RTL unit and for the vector set in
../vectors/.  `python3 w8a8_model.py --self-check` proves the corner cases;
`--emit` writes the vectors.

Run:
    python3 w8a8_model.py --self-check
    python3 w8a8_model.py --emit ../vectors/w8a8_vectors.txt --random 4000
"""
import argparse
import random
import struct

MASK64 = (1 << 64) - 1
RQ8_LIMIT = 140737488355327          # 2^47 - 1
SCALE_MIN_BITS = 0x37800000          # 2^-16
SCALE_MAX_BITS = 0x47800000          # 2^16


def f32_bits(value):
    return struct.unpack("<I", struct.pack("<f", value))[0]


def bits_f32(bits):
    return struct.unpack("<f", struct.pack("<I", bits & 0xFFFFFFFF))[0]


def contract_scale(bits):
    """finite_positive(scale) && 2^-16 <= scale <= 2^16, done on the bit pattern.

    For positive finite floats the bit pattern is monotonic, so the range test
    on bits is equivalent to the float comparison in C (and exact at the ends).
    """
    exponent = (bits >> 23) & 0xFF
    if exponent == 0xFF:                    # inf / nan
        return False
    if (bits & 0x7FFFFFFF) == 0:            # +/-0
        return False
    if bits >> 31:                          # negative
        return False
    return SCALE_MIN_BITS <= bits <= SCALE_MAX_BITS


def rne_div(numerator, denominator):
    """round_divide_even_u64: round-half-to-even of an unsigned division."""
    quotient, remainder = divmod(numerator, denominator)
    half = denominator >> 1
    if remainder > half or (remainder == half and (denominator & 1) == 0 and (quotient & 1)):
        quotient += 1
    return quotient


def int32_scale_to_q5_11(value, scale_bits):
    """Returns (status, result_q5_11)."""
    value = ((value + (1 << 31)) & 0xFFFFFFFF) - (1 << 31)      # wrap to int32
    if not contract_scale(scale_bits):
        return -2, 0
    exponent = (scale_bits >> 23) & 0xFF
    significand = 0x800000 | (scale_bits & 0x7FFFFF)
    magnitude = -value if value < 0 else value
    product = magnitude * significand
    shift = exponent - 139
    scaled = product << shift if shift >= 0 else rne_div(product, 1 << -shift)
    if value < 0:
        return 0, (-32768 if scaled >= 32768 else -scaled)
    return 0, (32767 if scaled >= 32767 else scaled)


def q22_requantize_int8(value_q22, scale_bits):
    """Returns (status, result_int8)."""
    if not contract_scale(scale_bits):
        return -2, 0
    if value_q22 < -RQ8_LIMIT - 1 or value_q22 > RQ8_LIMIT:
        return -3, 0
    exponent = (scale_bits >> 23) & 0xFF
    significand = 0x800000 | (scale_bits & 0x7FFFFF)
    magnitude = -value_q22 if value_q22 < 0 else value_q22
    shift = 128 - exponent
    if shift >= 0:
        if magnitude > (MASK64 >> shift):        # the C overflow check: saturate
            return 0, (-128 if value_q22 < 0 else 127)
        numerator = magnitude << shift
    else:
        numerator = magnitude >> -shift
    rounded = rne_div(numerator, significand)
    if value_q22 < 0:
        return 0, (-128 if rounded >= 128 else -rounded)
    return 0, (127 if rounded >= 127 else rounded)


# --------------------------------------------------------------------------- #
#  self-check: every corner the C comments call out, with hand-computed values
# --------------------------------------------------------------------------- #
def self_check():
    one, half, two = f32_bits(1.0), f32_bits(0.5), f32_bits(2.0)
    q = int32_scale_to_q5_11
    r = q22_requantize_int8
    cases = [
        # name, actual, expected
        ("q511 1*1.0",            q(1, one)[1],                       2048),
        ("q511 -1*1.0",           q(-1, one)[1],                      -2048),
        ("q511 15*1.0",           q(15, one)[1],                      30720),
        ("q511 16*1.0 sat+",      q(16, one)[1],                      32767),
        ("q511 -16*1.0 sat-",     q(-16, one)[1],                     -32768),
        ("q511 1*2^-16 rounds 0", q(1, SCALE_MIN_BITS)[1],            0),
        ("q511 1*2^16 sat+",      q(1, SCALE_MAX_BITS)[1],            32767),
        ("q511 0*1.0",            q(0, one)[1],                       0),
        ("q511 scale=0 -> -2",    q(1, 0x00000000)[0],                -2),
        ("q511 scale<0 -> -2",    q(1, 0xBF800000)[0],                -2),
        ("q511 scale=inf -> -2",  q(1, 0x7F800000)[0],                -2),
        ("q511 scale=nan -> -2",  q(1, 0x7FC00000)[0],                -2),
        ("q511 just below 2^-16", q(1, SCALE_MIN_BITS - 1)[0],        -2),
        ("q511 just above 2^16",  q(1, SCALE_MAX_BITS + 1)[0],        -2),
        ("rq8 1.0*1.0",           r(1 << 22, one)[1],                 1),
        ("rq8 3.0*1.0",           r(3 << 22, one)[1],                 3),
        ("rq8 0.5 tie -> 0",      r(1 << 21, one)[1],                 0),
        ("rq8 1.5 tie -> 2",      r(3 << 21, one)[1],                 2),
        ("rq8 126.5 tie -> 126",  r((126 << 22) + (1 << 21), one)[1], 126),
        ("rq8 127.5 -> sat 127",  r((127 << 22) + (1 << 21), one)[1], 127),
        ("rq8 -127.5 -> -128",    r(-(127 << 22) - (1 << 21), one)[1], -128),
        ("rq8 +2^47-1 -> sat",    r(RQ8_LIMIT, one)[1],               127),
        ("rq8 -2^47 -> -128",     r(-RQ8_LIMIT - 1, one)[1],          -128),
        ("rq8 +2^47 -> -3",       r(RQ8_LIMIT + 1, one)[0],           -3),
        ("rq8 scale=0 -> -2",     r(1, 0x00000000)[0],                -2),
        ("rq8 1.0*0.5",           r(1 << 22, half)[1],                2),
        ("rq8 1.0*2.0",           r(1 << 22, two)[1],                 0),  # 0.5 ties to 0
    ]
    bad = [(n, a, e) for n, a, e in cases if a != e]
    for name, actual, expected in cases:
        print("%-26s %8d  expect %8d  %s" % (name, actual, expected, "ok" if actual == expected else "FAIL"))
    print()
    if bad:
        raise SystemExit("%d self-check failure(s)" % len(bad))
    print("self-check: %d/%d ok" % (len(cases), len(cases)))


# --------------------------------------------------------------------------- #
#  vector set for the RTL testbench
# --------------------------------------------------------------------------- #
SCALES = [
    0x00000000, 0x80000000, 0x00000001, 0x007FFFFF,   # zero, -0, min subnormal, max subnormal
    0x37800000, 0x377FFFFF, 0x47800000, 0x47800001,   # 2^-16 and its neighbours, 2^16
    0x3F800000, 0x3F000000, 0x40000000, 0xBF800000,   # 1, 0.5, 2, -1
    0x7F800000, 0xFF800000, 0x7FC00000,               # +inf, -inf, nan
    0x34000000, 0x4B000000, 0x3D800000, 0x44800000,   # 2^-23, 2^23, 0.0625, 1024
]
Q511_VALUES = [
    0, 1, -1, 2, -2, 15, -15, 16, -16, 32767, -32768,
    2047, -2047, 2048, -2048, 4095, -4095, 65535, -65536,
    (1 << 31) - 1, -(1 << 31),
]
RQ8_VALUES = [
    0, 1, -1, 1 << 21, -(1 << 21), 3 << 21, -(3 << 21),
    (126 << 22) + (1 << 21), (127 << 22) + (1 << 21), -((127 << 22) + (1 << 21)),
    RQ8_LIMIT, -RQ8_LIMIT - 1, RQ8_LIMIT + 1, -RQ8_LIMIT - 2,
    1 << 22, -(1 << 22), 127 << 22, -(128 << 22),
]


def to_u64(value):
    return value & MASK64


def build_rows(random_count):
    """The vector set as (op, value_u64, scale_bits, status, result_bits)."""
    rows = []
    for scale in SCALES:
        for value in Q511_VALUES:
            status, result = int32_scale_to_q5_11(value, scale)
            rows.append((0, to_u64(value), scale, status, to_u64(result) & 0xFFFF))
        for value in RQ8_VALUES:
            status, result = q22_requantize_int8(value, scale)
            rows.append((1, to_u64(value), scale, status, to_u64(result) & 0xFF))

    rng = random.Random(20261208)          # frozen seed: same file on every machine
    for _ in range(random_count):
        scale = rng.choice(SCALES[:8] + [0x3F800000, 0x40000000, 0x3F000000,
                                         0x3D800000, 0x44800000, 0x37800001, 0x477FFFFF])
        if rng.random() < 0.5:
            value = rng.choice([rng.randint(-(1 << 31), (1 << 31) - 1),
                                rng.randint(-70000, 70000)])
            status, result = int32_scale_to_q5_11(value, scale)
            rows.append((0, to_u64(value), scale, status, to_u64(result) & 0xFFFF))
        else:
            value = rng.choice([rng.randint(-RQ8_LIMIT, RQ8_LIMIT),
                                rng.randint(-(1 << 30), 1 << 30)])
            status, result = q22_requantize_int8(value, scale)
            rows.append((1, to_u64(value), scale, status, to_u64(result) & 0xFF))
    return rows


def emit(path, random_count):
    rows = build_rows(random_count)
    with open(path, "w", encoding="ascii") as fh:
        fh.write("# op value_u64_hex scale_u32_hex status result_hex\n")
        fh.write("# op: 0 = int32_scale_to_q5_11 (result 16-bit), 1 = q22_requantize_int8 (result 8-bit)\n")
        fh.write("# status: 0 ok, -2 scale contract (result undefined), -3 value range (result undefined)\n")
        for op, value, scale, status, result in rows:
            fh.write("%d %016x %08x %d %04x\n" % (op, value, scale, status, result))
    return len(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-check", action="store_true")
    ap.add_argument("--emit", default="")
    ap.add_argument("--random", type=int, default=4000)
    args = ap.parse_args()
    if args.self_check:
        self_check()
    if args.emit:
        n = emit(args.emit, args.random)
        print("wrote %d vectors to %s" % (n, args.emit))


if __name__ == "__main__":
    main()
