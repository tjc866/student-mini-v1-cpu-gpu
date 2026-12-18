
## 追加：WSL 重启杀掉了全量 gatesim → 加 checkpoint/resume + systemd 自启动（2026-12-18 09:5x）

- **事故**：02:38 起的全量 gatesim（pid 3026）在 09:49 被 WSL 重启杀掉（`uptime` = 0 min），
  跑了 7h05m，`gate/out-full-pnr/` 空、日志 0 字节 —— 什么都没落盘，7 小时白跑
- **修复 1：gatesim 加 checkpoint/resume**（`sources/tools/gatesim/gatesim.cpp`，备份 `gatesim.cpp.bak-preckpt`）
  - 新选项 `--ckpt FILE --ckpt-every N`：从 checkpoint 恢复（文件存在时自动 RESUME 并 seek 到 trace 流位置），
    每 N 个 cycle 原子写一次（tmp+rename）。保存全部 net 状态 + macro 存储/端口寄存器 + flop dirty 组
    + checked/mismatched/窗口基线 + trace 位置。编译：`g++ -O3 -march=native -std=c++17 -o gate/work/gatesim2 ...`
  - 20k 验证（P&R 网表）：无 ckpt 时 **0 mismatch**（14.5s，约 1375 cyc/s，旧 -O2 是 15.75s/1270）；
    中途 kill -9 @cursor=10294 → resume → `cycles=20001 checked=20001 mismatched=0 races=0`（与不中断一致）
  - 测试脚本 `.agent/ckpt_test.sh`
- **修复 2：user systemd unit 保活**：`~/.config/systemd/user/gatesim-full.service`
  （`Restart=always`，`ExecStart=.agent/run_full_pnr_gatesim_ckpt.sh`，脚本循环：已有 gatesim2 在跑就等、有
  `gatesim.json` 就停、否则带 `--ckpt` 续跑）+ `loginctl enable-linger TJC` → WSL 再重启会自动从 ckpt 续跑
  - 安装脚本 `.agent/install_gatesim_service.sh`
- **当前**：gatesim2 pid 540 在跑（09:54 启动，`systemctl --user status gatesim-full`），
  每 500k cycles 写 `gate/out-full-pnr/ckpt.bin`（日志有 `CKPT cursor=...` 行），
  日志 `gate/logs/gatesim-full-pnr.log`；ETA ≈ 110M / 1375 ≈ 22.2h → 明早 ~08:00
- 下一步：等 `gate/out-full-pnr/gatesim.json`（`mismatched_cycles` 应为 0）→ 报告里写 A2 优化前整芯片布线后网表 1000 题证据
