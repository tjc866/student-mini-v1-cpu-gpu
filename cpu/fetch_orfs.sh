#!/usr/bin/env bash
# 后台拉取物理流程需要的源码（ORFS aabf2a + 子模块）。
# 网络不稳，带重试；日志在 /tmp/orfs-fetch.log。
#
# 用法：bash cpu/fetch_orfs.sh
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$ROOT/sources/third_party/src"
LOG=/tmp/orfs-fetch.log
COMMIT=aabf2a39   # sources.lock.json 里锁定的 ORFS 版本

mkdir -p "$SRC"

nohup bash -c "
  set -x
  cd '$SRC' || exit 1
  rm -rf openroad-flow-scripts
  for i in 1 2 3; do
    git -c url.'https://ghfast.top/https://github.com/'.insteadOf='https://github.com/' \\
        clone --depth 50 https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts.git \\
        openroad-flow-scripts && break
    rm -rf openroad-flow-scripts
    sleep 20
  done
  cd openroad-flow-scripts || exit 1
  git checkout $COMMIT 2>/dev/null || echo 'CHECKOUT-FAILED'
  for i in 1 2 3; do
    git -c url.'https://ghfast.top/https://github.com/'.insteadOf='https://github.com/' \\
        submodule update --init --recursive --depth 1 && break
    sleep 20
  done
  echo ORFS-DONE
" > "$LOG" 2>&1 &

echo "已在后台启动，日志：$LOG"
echo "查看进度：tail -5 $LOG"
echo "完成后：du -sh $SRC/openroad-flow-scripts"
