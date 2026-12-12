#!/usr/bin/env bash
# 测 gatesim 引擎速度：用全 0 输入跑 N 个周期并计时。
# 前提：先跑过 gate/run_gate_compile.sh
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 1
GATE=$ROOT/gate
CYCLES=${1:-20000}
mkdir -p "$GATE/work" "$GATE/logs" "$GATE/work/out-speed"

[ -f "$GATE/work/program/program.txt" ] || { echo "先跑 gate/run_gate_compile.sh"; exit 1; }

echo "=== 编译 gatesim 引擎 ==="
g++ -O2 -std=c++17 -o "$GATE/work/gatesim" sources/tools/gatesim/gatesim.cpp
echo "ok"

echo "=== 生成全 0 轨迹（$CYCLES 周期）==="
python3 - "$CYCLES" <<'PY'
import sys
from pathlib import Path
n = int(sys.argv[1])
INPUTS = [("asic_reset_i",1),("build_soc_coursesimsoc_dfi_p0_rddata",128),
          ("build_soc_coursesimsoc_dfi_p0_rddata_valid",1),("serial_sink_data",8),
          ("serial_sink_valid",1),("serial_source_ready",1)]
OUT = [("build_soc_coursesimsoc_dfi_p0_act_n",1),("build_soc_coursesimsoc_dfi_p0_cas_n",1),
       ("build_soc_coursesimsoc_dfi_p0_cke",1),("build_soc_coursesimsoc_dfi_p0_cs_n",1),
       ("build_soc_coursesimsoc_dfi_p0_odt",1),("build_soc_coursesimsoc_dfi_p0_ras_n",1),
       ("build_soc_coursesimsoc_dfi_p0_rddata_en",1),("build_soc_coursesimsoc_dfi_p0_reset_n",1),
       ("build_soc_coursesimsoc_dfi_p0_we_n",1),("build_soc_coursesimsoc_dfi_p0_wrdata_en",1),
       ("build_soc_coursesimsoc_dfi_p0_address",13),("build_soc_coursesimsoc_dfi_p0_bank",2),
       ("build_soc_coursesimsoc_dfi_p0_wrdata",128),("build_soc_coursesimsoc_dfi_p0_wrdata_mask",16),
       ("serial_sink_ready",1),("serial_source_data",8),("serial_source_valid",1),("sim_trace",1)]
lines = ["L C sys_clk 1"] + [f"L I {a} {b}" for a,b in INPUTS] + [f"L O {a} {b}" for a,b in OUT]
lines += ["I 0 " + "0"*((sum(b for _,b in INPUTS)+3)//4), f"E {n}"]
Path("gate/work/dummy.trace").write_text("\n".join(lines)+"\n")
print("ok")
PY

echo "=== 运行并计时 ==="
START=$(date +%s.%N)
"$GATE/work/gatesim" "$GATE/work/program/program.txt" "$GATE/work/program/saifmap.txt" \
    "$GATE/work/dummy.trace" "$GATE/work/out-speed" > "$GATE/logs/gatesim-speed.log" 2>&1
END=$(date +%s.%N)
awk -v s="$START" -v e="$END" -v n="$CYCLES" 'BEGIN{d=e-s; printf "周期 %d，用时 %.1f s，速度 %.0f 周期/秒\n", n, d, n/d}'
grep -o '"cycles": [0-9]*' "$GATE/work/out-speed/gatesim.json" 2>/dev/null | head -1
