#!/usr/bin/env bash
python3 - <<'PY'
import zstandard, json
p='/mnt/c/Users/田家臣/Downloads/session.v4.jsonl.zstd'
d = zstandard.ZstdDecompressor()
with open(p,'rb') as f:
    data = d.stream_reader(f).read()
txt = data.decode('utf-8','ignore')
for kw in ['评分', '打分', '清单', '得分', '总分', '评阅']:
    print(kw, txt.count(kw))
PY
