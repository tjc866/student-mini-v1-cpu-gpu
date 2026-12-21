#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "=== gate/pnr 下与整芯片相关的脚本（含 top / final）==="
ls gate/pnr/*.tcl
echo "=== 找提到 top.v 的脚本 ==="
grep -ln "top.v" gate/pnr/*.tcl 2>/dev/null
echo "=== gate/logs 里 pnr 相关 ==="
ls gate/logs | grep -iE "pnr|route|top" | head -20
