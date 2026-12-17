#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
cat >> HANDOFF.md <<'EOF'

## 追加：轨迹周期口径（2026-12-18 02:5x）

- `gate/soc/soc_trace.txt`：I 行 75,174、O 行 422,036，最后事件 cycle 109,998,623（edge），E=109,998,624
- 轨迹的"cycle"= **上升沿数**（2 edge/周期）→ 110M edge ≈ **55M 周期**；
  与 RTL 基准 45.79M 周期差 ~9.2M（仿真在 1000 题跑完后还多跑了 ~9.2M 周期的尾段）
- 所以 gatesim 全量要跑 110M 个"cycle"（对它来说 cycle=edge）=约 24h ✓（E 109998624 是对的）
EOF
echo ok
