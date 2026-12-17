#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/.agent/yostest || exit 1
yosys litex_style.ys 2>&1 | grep -a 'MEMORY_DFF\|Checking read port\|transparent\|Warning' | head -12
echo "=== mem cell params ==="
grep -aE 'parameter \\(RD|WR|ABITS|WIDTH|SIZE)' /tmp/t_litex.il | head -20
echo "=== RD_ADDR / RD_CLK ==="
grep -a 'connect \\RD_ADDR\|connect \\RD_CLK\|connect \\RD_EN' /tmp/t_litex.il | head -6
