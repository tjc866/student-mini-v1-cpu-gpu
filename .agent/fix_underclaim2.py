from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
n = 0
def rep(old, new):
    global t, n
    if old in t:
        t = t.replace(old, new, 1); n += 1
    else:
        print('MISS:', old[:70].replace('\n', ' '))

# C.2 的“没有抽取 SPEF” → 已有 global-route SPEF（§C.8.4）
rep("**缺失**：**没有抽取 SPEF**（布线未完成），因此\"抽取后的连线延时\"\n这一侧的对照数据**不存在**。按清单要求\"两边都有\"才 2 分 → **这一项只能算 1 分**。",
    "**（后来已补）**：有了 global-route 的 SPEF（`gate/pnr/unit_gr.spef`，57,890 nets）后，\n"
    "C.8.4 已做「SPEF 连线延时 ↔ Elmore 手算」的逐项对照（§C.8.4）。CSV 里报的是\n"
    "\"没有做 detailed-route 的 SPEF 抽取\"——这一条仍然成立（只有 global-route 估算）。")

# C.3 的“没有跑 report_power” item 2
rep("2. **没有跑 `report_power`**（布线未完成，无法做布后功耗分析）。",
    "2. ~~没有跑 `report_power`~~ → **后来补了**（§C.8.3：report_power 1.402 mW，α=0.00473）。")

# G10 天线
rep("| G10 Antenna | 0 | ❌ 未布线 | — |",
    "| G10 Antenna | 0 | ⚠️ 单元级已布线；**天线检查未跑**（OpenROAD 有 `check_antennas`，但 P&R 会话没保存 odb）| — |")

# G11/G12/G13 未布线 → 单元级已布线（但 LVS/GDS 未做）
rep("| G11 宏/PDN | 37 宏全供电 | ❌ 未布线 | — |",
    "| G11 宏/PDN | 37 宏全供电 | ⚠️ 单元级无宏（整芯片未做） | — |")
rep("| G12 LVS | DEF↔Verilog 0 差异 | ❌ 未布线 | — |",
    "| G12 LVS | DEF↔Verilog 0 差异 | ❌ 未做（单元级 P&R 未导出 DEF/V） | — |")
rep("| G13 GDS | 顶层合并 | ❌ 未生成 | — |",
    "| G13 GDS | 顶层合并 | ❌ 未生成 | — |")

p.write_text(t, encoding='utf-8')
print('applied', n)

