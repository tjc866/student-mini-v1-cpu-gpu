#!/usr/bin/env bash
set -u
python3 - <<'PY'
import os, zipfile, time
src = '/mnt/c/Users/田家臣/Desktop/yangcheng'
out = '/mnt/c/Users/田家臣/Desktop/yangcheng.zip'
tmp = out + '.new'
t0 = time.time(); n = 0; tot = 0
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for dirpath, dirnames, filenames in os.walk(src):
        rel = os.path.relpath(dirpath, os.path.dirname(src)).replace(os.sep, '/')
        z.write(dirpath, rel + '/')
        for fn in filenames:
            p = os.path.join(dirpath, fn)
            arc = os.path.relpath(p, os.path.dirname(src)).replace(os.sep, '/')
            z.write(p, arc)
            n += 1; tot += os.path.getsize(p)
        if n and n % 500 < len(filenames):
            print('  ...', n, 'files, %.0f MB, %.0fs' % (tot / 1e6, time.time() - t0), flush=True)
os.replace(tmp, out)
print('zip written: %d files, uncompressed %.1f MB, zip %.1f MB, %.0fs' % (
    n, tot / 1e6, os.path.getsize(out) / 1e6, time.time() - t0))
z = zipfile.ZipFile(out)
bad = z.testzip()
print('testzip:', 'OK' if bad is None else ('BAD ' + str(bad)))
names = z.namelist()
print('entries', len(names))
print('new doc present:', 'yangcheng/GitHub仓库链接.md' in names)
PY
