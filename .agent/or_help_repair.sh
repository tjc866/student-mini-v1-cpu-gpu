#!/usr/bin/env bash
ROOT=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu
OR=$ROOT/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD/build/bin/openroad
export LD_LIBRARY_PATH="$HOME/tools/spdlog115/lib:${LD_LIBRARY_PATH:-}"
cat > /tmp/help3.tcl <<'EOT'
help *repair*
help *buffer*
exit
EOT
timeout 60 "$OR" -no_init -exit /tmp/help3.tcl 2>&1 | head -20
