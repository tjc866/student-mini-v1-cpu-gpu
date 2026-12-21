import json
from pathlib import Path
root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
ours = (root/'sources/third_party/src/vortex/build/tests/regression/w8a8ops/result-w1000-a.txt').read_text().splitlines()
gold = [json.loads(l) for l in (root/'data/golden/vectors.jsonl').read_text().splitlines()]
l981 = ours[981].split()
o = [int(x) for x in l981[12:20]]
print('ours 981:', o)
# 找是否等于某题的 golden
for i, g in enumerate(gold):
    gb = [x & 0xFFFF for x in g['golden']['output_bits'][:8]]
    if gb == o:
        print('matches golden case', i, g['case']['id'])
        break
else:
    print('no golden match')
# 看 981 的输入有什么特别
print('case981:', gold[981]['case']['id'], gold[981]['case']['scenario'], gold[981]['case']['shape'])
print('protocol:', gold[981]['inputs']['protocol'])
# 981 前后的题
for i in [979, 980, 981, 982, 983]:
    print(i, gold[i]['case']['id'], gold[i]['case']['scenario'], gold[i]['case']['operator'])
