
## 🎉 追加：整芯片门级 1000 题（优化前布线后网表）0 失配 —— A2 第四处补齐（2026-12-18 19:02）

- **19:02:32 gatesim 跑完**：`gate/out-full-pnr/gatesim.json`
  `cycles=109,998,624`、`checked_cycles=109,998,624`、**`mismatched_cycles=0`**、`races=0`、
  `first_mismatch_cycle=-1`；nets 92,937 / elements 85,846 / flops 6,501 / macros 14 /
  saif_instances 79,347 / saif_pins 280,920；`gate/out-full-pnr/window.saif` 24.9 MB 也在
- 网表：`gate/pnr/unit_full.v`（14 宏、76,355 单元、11,951,319 µm²、51% 利用率）+ `unit_full_fixed.v`（70 pin 还原）
- 轨迹：`gate/soc/soc_trace.txt`（I 75,174 / O 422,036，E=109,998,624 = 45.79M 拍 + ~9.2M 尾段）
- 做法：gatesim2（-O3 native）+ `--ckpt` 每 500k 事件落盘 + user systemd unit `gatesim-full.service` +
  Windows keeper（`wsl.exe -e sleep`）防止 WSL 空闲关 VM；WSL 10:00 重启那次的教训见上一条
- **A2 四处齐**（优化前 RTL / 优化后 RTL / 优化后布线后网表 / 优化前布线后网表）→ 系数 ×1.00（16 分从 13.6 → 16）
- **自评：94–95 → 97–98**；还剩 A3.5（Nano 在布线后网表上复现，需整芯片优化后网表）0/2
- 报告已更新：`cpu/REPORT.md`（第 21/337/630–631/718/734/881/1787/1790/1795 行 + 新增 **§C.24**）、
  `优化最终报告-技术交底书.md`（A2 ×1.00、四处测试、自评合计、未完成两处）；桌面用 `.agent/sync_desktop.sh`
  （post-commit hook 自动同步）→ Desktop 的 `REPORT-完整版.md` / `优化最终报告-技术交底书.md`
