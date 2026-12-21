#!/usr/bin/env bash
ls -l "/mnt/c/Users/田家臣/Downloads/" | grep -i "open-soc" 
which 7z 7za 7zr 2>/dev/null
echo "=== 用 7z 列内容 ==="
for f in "/mnt/c/Users/田家臣/Downloads/open-soc-ai-labs.7z" "/mnt/c/Users/田家臣/Downloads/open-soc-ai-labs (1).7z"; do
  echo "--- $f"
  timeout 120 7z l "$f" 2>&1 | grep -iE "vortex_sp|sram|\.lib" | head -20
done
