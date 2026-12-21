#!/usr/bin/env bash
python3 - <<'PY'
import py7zr, re
for f in ["/mnt/c/Users/田家臣/Downloads/open-soc-ai-labs.7z", "/mnt/c/Users/田家臣/Downloads/open-soc-ai-labs (1).7z"]:
    z = py7zr.SevenZipFile(f, 'r')
    names = z.getnames()
    print("="*20, f, len(names))
    hits = [n for n in names if re.search(r'vortex_sp|sram|\.lib$|\.lef$', n, re.I)]
    print('hits:', len(hits))
    for n in hits[:40]:
        print('  ', n)
    z.close()
PY
