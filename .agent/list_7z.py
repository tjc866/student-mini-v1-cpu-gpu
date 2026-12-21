#!/usr/bin/env bash
python3 - <<'PY'
import py7zr
for f in ["/mnt/c/Users/田家臣/Downloads/open-soc-ai-labs.7z", "/mnt/c/Users/田家臣/Downloads/open-soc-ai-labs (1).7z"]:
    try:
        z = py7zr.SevenZipFile(f, 'r')
        names = z.getnames()
        print(f, 'files:', len(names))
        for n in names:
            print('  ', n)
        z.close()
    except Exception as e:
        print(f, 'ERR', e)
PY
