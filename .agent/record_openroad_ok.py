"""记录 OpenROAD 成功了。"""
from pathlib import Path

p = Path("HANDOFF.md")
t = p.read_text(encoding="utf-8")
add = """

---

# 🎉 OpenROAD 已构建成功（2026-12-14 12:42）

## 状态：可用

```
$ sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/bin/openroad -version
90e29809c3d41f5ad289576e4c0c05b80c700bcd

$ openroad -no_init -exit  (读 6_final.v.gz)
READ_OK
```

二进制 121.4 MB，位于：

```
sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/bin/openroad
```

## 五个卡点与解法（完整记录）

| # | 症状 | 根因 | 解法 |
|---|---|---|---|
| 1 | `cannot find -lzstd` | 链接路径没带系统库 | `export LIBRARY_PATH=/usr/lib/x86_64-linux-gnu:...` |
| 2 | 编译 `-j4` 被 Killed | 4 个重型文件并发 > 7 GB | `make -j2` |
| 3 | 链接 `lto1` Killed | LTO 单进程需 10–20 GB | 从 `link.txt` 删 `-flto`（**make 会重新生成，必须手动执行链接命令**） |
| 4 | `undefined reference to spdlog::logger::err_handler_` | **系统 spdlog 1.15 的签名是非 const，我编的 1.16 是 const** | 编译 **spdlog 1.15.3**（用 OpenROAD 自带 fmt 12），`nm` 确认 6 处符号 |
| 5 | `ld terminated with signal 9` | bfd 把全部目标文件缓存进内存 | **`-Wl,--no-keep-memory -Wl,--reduce-memory-overheads`** |

**关键教训**：第 5 条才是最后的钥匙。前面一直以为要换 lld，其实 bfd 加两个参数就够。

## 可复用的一键链接命令

```bash
cd $OR/build
CMD=$(cat src/CMakeFiles/openroad.dir/link.txt | \\
      sed -e 's/-flto=[a-z0-9]*//g' -e 's/-flto//g' \\
          -e "s|/usr/lib/x86_64-linux-gnu/libspdlog\\.so[^ ]*|$HOME/tools/spdlog115/lib/libspdlog.a|g")
CMD=$(echo "$CMD" | sed "s|^g++ |g++ -Wl,--no-keep-memory -Wl,--reduce-memory-overheads |")
export LIBRARY_PATH="/usr/lib/x86_64-linux-gnu:$HOME/tools/spdlog115/lib:$LIBRARY_PATH"
bash -c "cd src && $CMD"
```

## 现在能做什么

| 能力 | 解锁的分数 |
|---|---|
| 综合我们的 RTL → 候选网表 | 门级比对（+8） |
| 布局布线 + 时序签核 | **晋升（+4）** |
| DRC / 天线检查 | 物理完整性 |

## 下一步

1. 用 OpenROAD 综合我们的 RTL（含 w8a8_mmio）
2. 得到候选网表 → gatesim 跑 1 个用例
3. 零失配 → 自动挂 1000 题
4. 同时可做 P&R → 时序签核 → 晋升
"""
if "OpenROAD 已构建成功" not in t:
    t = t + add
p.write_text(t, encoding="utf-8")
print("已记录 OpenROAD 成功")
