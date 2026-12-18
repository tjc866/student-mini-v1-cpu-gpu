#!/usr/bin/env bash
# Install (or reinstall) the user-level systemd unit that keeps the whole-chip
# gatesim full run alive across WSL restarts (resumes from checkpoint).
set -eu
mkdir -p "$HOME/.config/systemd/user"
cat > "$HOME/.config/systemd/user/gatesim-full.service" <<'EOF'
[Unit]
Description=whole-chip gatesim full run (pre-optimization P&R netlist, checkpointed)
After=local-fs.target

[Service]
Type=simple
ExecStart=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/run_full_pnr_gatesim_ckpt.sh
Restart=on-failure
RestartSec=5

[Install]
WantedBy=default.target
EOF
loginctl enable-linger "$USER" 2>&1 || true
systemctl --user daemon-reload
systemctl --user enable --now gatesim-full.service
sleep 3
systemctl --user --no-pager status gatesim-full.service | head -12
pgrep -af 'gatesim2' | head -3
