#!/usr/bin/env bash
# 等 OpenROAD 编译完成后，自动跑块级物理（w8a8_mmio），并把指标存到 gate/logs/。
# 全程无需人工干预；日志写在 gate/logs/block-*.log（工作区内，可被读取）。
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
ROOT=$PWD
ORFS=$ROOT/sources/third_party/src/openroad-flow-scripts
BIN=$ORFS/tools/OpenROAD/build/bin/openroad
RUN=$ROOT/gate/logs
mkdir -p "$RUN"

export PDK_ROOT="$HOME/.volare/volare/sky130/versions/7519dfb04400f224f140749cda44ee7de6f5e095"
export PATH="$HOME/.local/bin:$PATH"

echo "=== 等待 OpenROAD 二进制 $(date '+%F %T') ===" | tee "$RUN/block-wait.log"
for i in $(seq 1 200); do
    if [ -x "$BIN" ]; then
        echo "二进制就绪: $BIN" | tee -a "$RUN/block-wait.log"
        break
    fi
    if ! pgrep -f "make -j[0-9]* openroad" >/dev/null 2>&1 && [ $i -gt 3 ]; then
        echo "make 已退出且无二进制，放弃" | tee -a "$RUN/block-wait.log"
        tail -5 /tmp/openroad-main3.log >> "$RUN/block-wait.log" 2>/dev/null
        exit 1
    fi
    sleep 30
done

[ -x "$BIN" ] || { echo "超时，二进制仍不存在"; exit 1; }

# 部署到 ORFS 预期位置
mkdir -p "$ORFS/tools/install/OpenROAD/bin"
cp -f "$BIN" "$ORFS/tools/install/OpenROAD/bin/openroad"

echo "=== 跑 ORFS 流程 $(date '+%F %T') ==="
cd "$ORFS/flow" || exit 1
make DESIGN_CONFIG=./designs/sky130hd/w8a8_mmio/config.mk \
     OPENROAD_EXE="$ORFS/tools/install/OpenROAD/bin/openroad" \
     YOSYS_EXE="$(command -v yosys)" \
     NUM_CORES=4 > "$RUN/block-run.log" 2>&1
RC=$?
echo "make rc=$RC" | tee -a "$RUN/block-run.log"

echo "=== 指标 ==="
{
  echo "--- 最终报告 ---"
  for f in "$ORFS/flow/reports/sky130hd/w8a8_mmio"/*/final_report.txt; do
      [ -f "$f" ] && { echo "== $f"; head -40 "$f"; }
  done
  echo "--- 面积 ---"
  grep -i "Design area" "$RUN/block-run.log" | tail -3
  echo "--- WNS ---"
  grep -iE "worst slack|ws \(" "$RUN/block-run.log" | tail -5
  echo "--- 输出文件 ---"
  ls -l "$ORFS/flow/results/sky130hd/w8a8_mmio"/*/6_final.* 2>/dev/null | head -6
} | tee "$RUN/block-metrics.txt"
echo "=== 完成 $(date '+%F %T') ==="
