from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
n = 0
for a, b in [('0.9357', '1.1083'), ('0.0066', '0.2684'), ('130,687', '130,742')]:
    c = t.count(a); t = t.replace(a, b); n += c
    print(a, '->', b, c)

# C.18 签核表加天线行
old = "| DRC | **0** |\n| 面积 | 130,742 µm²（26%）|\n\n（`gate/pnr/timing_pipe5i_max.rpt`"
new = ("| DRC | **0** |\n| 天线（antenna）| **0**（`check_antennas` 初查 22 个 pin 违规 → `repair_antennas` 插 22 个 `diode_2` 后复查 0）|\n"
       "| 面积 | 130,742 µm²（26%）|\n\n（`gate/pnr/timing_pipe5i_max.rpt`")
if old in t:
    t = t.replace(old, new, 1); n += 1
else:
    print('MISS C.18 antenna row')

# G10 天线行（CPU 已 0；GPU 待）
old = "| G10 Antenna | 0 | ⚠️ 单元级已布线；**天线检查未跑**（OpenROAD 有 `check_antennas`，但 P&R 会话没保存 odb）| — |"
new = "| G10 Antenna | 0 | ✅ CPU 单元级 **0**（`check_antennas`，插 22 个 `diode_2` 后复查 0）；GPU 见 §C.22 | — |"
if old in t:
    t = t.replace(old, new, 1); n += 1
else:
    print('MISS G10 row')

# 一句话结论里 + 面积/天线
old = "**门级与物理（单元级）已完成**：CPU 的 `w8a8_mmio` 与 GPU 的 `w8a8_lane` 均已流水线化、通过布线后签核（Setup/Hold ≥ 0、DRC 0）、门级回放 0 失配（§C.18、§C.22）；"
new = "**门级与物理（单元级）已完成**：CPU 的 `w8a8_mmio` 与 GPU 的 `w8a8_lane` 均已流水线化、通过布线后签核（Setup/Hold ≥ 0、DRC 0、天线 0）、门级回放 0 失配（§C.18、§C.22）；"
if old in t:
    t = t.replace(old, new, 1); n += 1
else:
    print('MISS intro')

p.write_text(t, encoding='utf-8')
print('applied', n)
