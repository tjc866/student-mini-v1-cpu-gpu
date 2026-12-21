#!/usr/bin/env bash
set -uo pipefail
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
OR=$ROOT/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/bin/openroad
export LD_LIBRARY_PATH="$HOME/tools/spdlog115/lib:${LD_LIBRARY_PATH:-}"
cat > /tmp/holdhelp.tcl <<'EOT'
help *hold*
help repair_timing
help *delay*
exit
EOT
timeout -k 5 60 "$OR" -no_init -exit /tmp/holdhelp.tcl 2>&1 | head -40
