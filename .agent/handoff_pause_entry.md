
## 追加：暂停自动轮询（12:55）

- 目标已 **pause**（roundsStarted=1989/10000，revision 6），用户约定 19:00 左右发 "1" 再继续
- 仿真**不停**：pid 400 + systemd + Windows keeper 都还在，每 500k cycle 落盘 ckpt（12:54 已到 cursor=35,387,477，32.17%），ETA 今晚 ~19:00
- 续做时：`tail -1 gate/logs/gatesim-full-pnr.log` 看 checkpoint；跑完看 `gate/out-full-pnr/gatesim.json` 的 `mismatched_cycles` 应为 0
