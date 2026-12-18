
## 追加：WSL 空闲自动关机（vmIdleTimeout）→ 用 keeper 进程保活（2026-12-18 10:0x）

- **根因**：WSL2 在最后一个 `wsl -e` 会话退出后 ~4 分钟空闲就关 VM → 后台 gatesim 被杀；
  09:43 之后 6 分钟没跑 `wsl -e`（等用户消息）→ 09:49 VM 关；09:56 重启服务后 4 分钟没跑 wsl → 10:00:20 又关
  （journal：`systemd[427]: Stopping gatesim-full...` → 10:00:51 `systemd[1]: Started user@1000.service` 是新 boot）
- **修复**：Windows 侧拉一个独立进程 `wsl.exe -e sleep 100000000`（PID 42912，`Start-Process -WindowStyle Hidden`）
  保持一个 WSL 会话 → VM 不再空闲关机（**别杀它**；进程在 Windows 上，gate 完成前保持）
- 现在：10:00:51 开机后 user unit 自动起 gatesim2（pid 400，cursor 0 起），ETA ≈ 22.2h → **明早约 08:15**
  - `gate/out-full-pnr/ckpt.bin` 每 500k cycles（~6min）写一次；`gate/logs/gatesim-full-pnr.log` 有 `CKPT cursor=...`
  - `systemctl --user status gatesim-full` 看状态
- 教训：以后起长跑任务后**别留 >2 分钟的 wsl 空档**，或保留 keeper。
