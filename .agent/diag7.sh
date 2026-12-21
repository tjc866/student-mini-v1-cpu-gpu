#!/usr/bin/env bash
set -u
O=/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/third_party/src/openroad-flow-scripts/tools/OpenROAD
echo "=== who declares fmt 12.1.0 ==="
grep -rn "12\.1\.0" "$O" --include=CMakeLists.txt --include=*.cmake 2>/dev/null | head -10
echo "=== fmt targets in cache ==="
grep -n -iE "^fmt_|^FETCHCONTENT_SOURCE_DIR_FMT|^CMAKE_PROJECT" "$O/build/CMakeCache.txt" | head -20
echo "=== direct fmt includes in sources ==="
grep -rln '#include <fmt/' "$O/src" --include=*.cc --include=*.hh --include=*.h 2>/dev/null | head -20
echo "count:"; grep -rl '#include <fmt/' "$O/src" --include=*.cc --include=*.hh --include=*.h 2>/dev/null | wc -l
echo "=== spdlog includes count ==="; grep -rl '#include <spdlog/' "$O/src" --include=*.cc --include=*.hh --include=*.h 2>/dev/null | wc -l
echo "=== CMAKE_CXX_FLAGS ==="; grep -nE "^CMAKE_CXX_FLAGS|^CMAKE_BUILD_TYPE|^CMAKE_EXE_LINKER_FLAGS|INTERPROCEDURAL" "$O/build/CMakeCache.txt" | head
echo "=== fmt build dir ==="; ls "$O/build/_deps/fmt-build" 2>&1 | head
