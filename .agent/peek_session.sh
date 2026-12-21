#!/usr/bin/env bash
python3 - <<'PY'
import zstandard, json, io
p='/mnt/c/Users/田家臣/Downloads/session.v4.jsonl.zstd'
d = zstandard.ZstdDecompressor()
with open(p,'rb') as f:
    data = d.stream_reader(f).read()
print('bytes', len(data))
lines = data.decode('utf-8','ignore').splitlines()
print('lines', len(lines))
import collections
kinds = collections.Counter()
for l in lines[:5000]:
    try:
        o = json.loads(l)
        kinds[o.get('type') or o.get('kind') or list(o.keys())[0]] += 1
    except Exception:
        pass
print(kinds.most_common(15))
for l in lines[:3]:
    print('---', l[:400])
PY
