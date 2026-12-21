#!/usr/bin/env bash
P=$(ls -d ~/.volare/volare/sky130/versions/*/sky130A/libs.ref/sky130_sram_macros)
echo "P=$P"
ls "$P"
echo "=== lib ==="
ls "$P/lib" 2>/dev/null | head -30
echo "=== lef ==="
ls "$P/lef" 2>/dev/null | head -30
echo "=== verilog ==="
ls "$P/verilog" 2>/dev/null | head -10
