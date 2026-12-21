#!/usr/bin/env bash
F="/mnt/c/Users/田家臣/Downloads/open-soc-ai-labs.7z"
ls -l "$F"
head -c 16 "$F" | xxd | head -2
python3 -c "import py7zr; print('py7zr available')" 2>&1 | head -2
