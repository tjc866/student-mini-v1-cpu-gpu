#!/usr/bin/env bash
python3 - <<'PY'
import zstandard, json
p='/mnt/c/Users/田家臣/Downloads/session.v4.jsonl.zstd'
d = zstandard.ZstdDecompressor()
with open(p,'rb') as f:
    data = d.stream_reader(f).read()
lines = data.decode('utf-8','ignore').splitlines()
for l in lines:
    try:
        o = json.loads(l)
    except Exception:
        continue
    if o.get('type') == 'user/message':
        s = json.dumps(o, ensure_ascii=False)
        print('USER:', s[:300].replace('\\n',' '))
PY
