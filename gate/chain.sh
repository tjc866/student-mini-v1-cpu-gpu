#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
cd "$ROOT" || exit 1
GW=sources/build/student-mini/cpu/dc2ccfbd694e98562aabb83a0c4323cd39ccef13b8c944ffea7f26862c3448fe/soc/gateware
mkdir -p gate/logs gate/work
LOG=gate/logs/gate-chain.txt
: > "$LOG"

echo "=== 1) 重编 $(date '+%T')" | tee -a "$LOG"
( cd "$GW/obj_dir" && make -f Vsim.mk Vsim ) > gate/logs/build-dump.log 2>&1
BRC=$?
echo "build rc=$BRC" | tee -a "$LOG"
if [ $BRC -ne 0 ]; then
    grep -E "error:" gate/logs/build-dump.log | head -8 | tee -a "$LOG"; exit 1
fi

echo "=== 2) 导出 20 秒 ===" | tee -a "$LOG"
rm -f "$GW/ports.dump"
( cd "$GW" && timeout -k 5 20 ./obj_dir/Vsim < /dev/null > "$ROOT/gate/logs/simrun-dump.log" 2>&1 )
echo "字段数=$(head -1 "$GW/ports.dump" | awk '{print NF}') 行数=$(wc -l < "$GW/ports.dump")" | tee -a "$LOG"

echo "=== 3) 转轨迹 ===" | tee -a "$LOG"
python3 gate/dump2trace.py "$GW/ports.dump" gate/work/one.trace 2>&1 | tail -1 | tee -a "$LOG"
echo "I=$(grep -c '^I ' gate/work/one.trace) O=$(grep -c '^O ' gate/work/one.trace)" | tee -a "$LOG"

echo "=== 4) 回放 ===" | tee -a "$LOG"
rm -rf gate/work/out-one; mkdir -p gate/work/out-one
timeout -k 10 1200 gate/work/gatesim gate/work/program/program.txt gate/work/program/saifmap.txt \
    gate/work/one.trace gate/work/out-one > gate/logs/gatesim-one.log 2>&1
echo "replay rc=$?" | tee -a "$LOG"
CHK=$(python3 -c "import json;print(json.load(open('gate/work/out-one/gatesim.json'))['checked_cycles'])" 2>/dev/null || echo 0)
MIS=$(python3 -c "import json;print(json.load(open('gate/work/out-one/gatesim.json'))['mismatched_cycles'])" 2>/dev/null || echo -1)
echo "checked=$CHK mismatched=$MIS" | tee -a "$LOG"

if [ "${CHK:-0}" -gt 100 ] && [ "${MIS:--1}" -eq 0 ]; then
    echo "单用例通过 → 启动 1000 题" | tee -a "$LOG"
    cat > gate/run_full_1000.sh <<'EOS2'
#!/usr/bin/env bash
set -uo pipefail
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
GW=sources/build/student-mini/cpu/dc2ccfbd694e98562aabb83a0c4323cd39ccef13b8c944ffea7f26862c3448fe/soc/gateware
LOG=gate/logs/gate-1000.txt
echo "=== 录制开始 $(date '+%F %T')" >> "$LOG"
rm -f "$GW/ports.dump"
( cd "$GW" && ./obj_dir/Vsim < /dev/null > ../../../gate/logs/simrun-1000.log 2>&1 )
echo "录制结束 $(date '+%F %T') 行数 $(wc -l < "$GW/ports.dump")" >> "$LOG"
python3 gate/dump2trace.py "$GW/ports.dump" gate/work/full.trace 2>&1 | tail -1 >> "$LOG"
echo "=== 回放开始 $(date '+%F %T')" >> "$LOG"
rm -rf gate/work/out-full; mkdir -p gate/work/out-full
gate/work/gatesim gate/work/program/program.txt gate/work/program/saifmap.txt \
    gate/work/full.trace gate/work/out-full > gate/logs/gatesim-1000.log 2>&1
echo "回放结束 $(date '+%F %T')" >> "$LOG"
python3 -c "
import json;d=json.load(open('gate/work/out-full/gatesim.json'))
for k in ('cycles','checked_cycles','mismatched_cycles','first_mismatch_cycle'):print(k,'=',d.get(k))
" >> "$LOG" 2>&1
EOS2
    chmod +x gate/run_full_1000.sh
    nohup bash gate/run_full_1000.sh > /dev/null 2>&1 &
    echo "1000 题已后台启动 pid=$!" | tee -a "$LOG"
else
    echo "单用例未通过，不启动 1000 题" | tee -a "$LOG"
    tail -5 gate/logs/gatesim-one.log | tee -a "$LOG"
fi
