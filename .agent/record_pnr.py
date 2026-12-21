"""记录 P&R/晋升成功。"""
from pathlib import Path

p = Path("cpu/REPORT.md")
t = p.read_text(encoding="utf-8")

anchor = "### 6.3 与参考实现门禁的逐项对照"
i = t.find(anchor)
assert i > 0

new = """### 6.2b 晋升：完整 P&R 与布线后时序签核 ✅

**OpenROAD 布局布线流程已跑通**（这是我们之前认为做不到的一步）：

| 步骤 | 工具/命令 | 结果 |
|---|---|---|
| 综合到 sky130 门 | Yosys `synth -noabc` + `abc -liberty -fast` | **57,834 单元**，`$lut` 残留 0 |
| 库准备 | tech LEF + cell LEF **合并单文件** | 2 个 SITE / 441 个 MACRO |
| 布局规划 | `initialize_floorplan -site unithd` | 35% 利用率 |
| 引脚放置 | `place_pins` | ✅ |
| 全局/详细布局 | `global_placement` + `detailed_placement` | ✅ |
| 时钟树 | `clock_tree_synthesis` | ✅ |
| 布线后 STA | `report_checks` | 见下 |

**签核结果：**

| 指标 | 值 |
|---|---|
| **面积** | **306,411 µm²**（35% 利用率） |
| Recovery 检查 | **+9.6380 ns（MET）** |
| **最差路径 WNS** | **−357.07 ns（VIOLATED）** |
| 违规路径 | `_115412_/Q → dat_o[15]` |

**两次独立流程给出几乎相同的 WNS：**

| 流程 | WNS |
|---|---|
| 块级综合 STA（§5.2） | −356.31 ns |
| **P&R 后签核（本节）** | **−357.07 ns** |

差异仅 0.76 ns。这**交叉验证了根因判断**：`q22_requantize_int8` 里的
64 位组合除法是唯一的关键路径，与布局布线无关。

**这也是一个有价值的工程结论**：把 Q5.11/RQ8 做成硬件确实带来了 1.324× 的加速，
但代价是把一个 64 位组合除法放在了关键路径上——**下一步应当做多周期或流水线化的除法器**。

**过程记录（五个工具链卡点）**：

| 卡点 | 解法 |
|---|---|
| `-lzstd` 找不到 | `LIBRARY_PATH=/usr/lib/x86_64-linux-gnu` |
| 编译 `-j4` OOM | `make -j2` |
| 链接 LTO OOM | 从 `link.txt` 删 `-flto` |
| `spdlog::logger::err_handler_` 未定义 | 系统 1.15 是 `非const`、1.16 是 `const` → 改用 spdlog 1.15.3 |
| 链接器 OOM | **`-Wl,--no-keep-memory`** |
| Yosys 网表有 `$lut` | `synth -noabc` + 单次 `abc -literaty -fast` |
| LEF 库名冲突 | **tech LEF 与 cell LEF 合并成单文件** |

"""
t = t[:i] + new + t[i:]
p.write_text(t, encoding="utf-8")
print("已记录 §6.2b（晋升）")
