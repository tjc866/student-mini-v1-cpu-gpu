#!/usr/bin/env bash
find / -name 'memlib.md' 2>/dev/null | head -3
command -v yosys
ls -l "$(command -v yosys)" 2>/dev/null
echo "--- yosys docs:"
ls /usr/share/yosys 2>/dev/null | head -5
ls /usr/local/share/yosys 2>/dev/null | head -5
