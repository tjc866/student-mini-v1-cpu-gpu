import sys, random
sys.path.insert(0, '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/model')
import w8a8_model as M

SCALE = 0x3C800000  # 0.015625 — used by the 1000 questions, missing from tb_vec.hex
rows = []
# q5_11 (op 0) 边界 + 随机
q5 = [0, 1, -1, 2, -2, 32767, -32768, 32766, -32767, 70000, -70000,
      1 << 30, -(1 << 30), (1 << 31) - 1, -(1 << 31), 1000, -1000,
      0x40000000, -0x40000000, 12345, -12345, 0x7fff, -0x8000]
rng = random.Random(20261216)
q5 += [rng.randint(-(1 << 31), (1 << 31) - 1) for _ in range(120)]
for v in q5:
    st, r = M.int32_scale_to_q5_11(v, SCALE)
    rows.append((0, M.to_u64(v), SCALE, st, M.to_u64(r) & 0xFFFF))
# q22 (op 1)
q22 = [0, 1, -1, 2, -2, 1 << 20, -(1 << 20), M.RQ8_LIMIT, -M.RQ8_LIMIT,
       M.RQ8_LIMIT - 1, -(M.RQ8_LIMIT - 1), M.RQ8_LIMIT + 1, -(M.RQ8_LIMIT + 1),
       1 << 30, -(1 << 30), 0x123456789, -0x123456789, 7, -7, 100, -100]
q22 += [rng.randint(-M.RQ8_LIMIT, M.RQ8_LIMIT) for _ in range(120)]
for v in q22:
    st, r = M.q22_requantize_int8(v, SCALE)
    rows.append((1, M.to_u64(v), SCALE, st, M.to_u64(r) & 0xFF))

STATUS = {0: 0x0, -2: 0xE, -3: 0xD}
out = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/vec_scale_3c800000.hex'
with open(out, 'w') as f:
    for op, value, scale, status, result in rows:
        word = ((value & ((1 << 64) - 1)) << 64) \
             | ((scale & 0xFFFFFFFF) << 32) \
             | ((op & 0xF) << 28) \
             | ((STATUS[status] & 0xF) << 24) \
             | (result & 0xFFFFFF)
        f.write('%032x\n' % word)
print('rows', len(rows), 'out', out)
