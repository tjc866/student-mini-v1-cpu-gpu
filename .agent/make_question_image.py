# -*- coding: utf-8 -*-
# Build a NanoChat native image for an arbitrary question by patching a base image's
# user.utf8 + prompt.tokens segments and the matching header #defines.
import json, re, struct, sys
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
BASE = ROOT/'sources/build/student-mini/selected-native-image/0a7fb585f83b22a93e9bb9aa61b5583d1c0b2c44d82b9638aefc7a4af7838175'
CAND = ROOT/'sources/build/student-mini/native-nano/876398eac822028468e275044f350988a847429d5c3a2f3aed2be1e74ca47572/inputs.json'

def align(x):
    return (x + 63) // 64 * 64

q = sys.argv[1]
outdir = Path(sys.argv[2])
inp = json.loads(CAND.read_text(encoding='utf-8'))
chars = inp['tokenizer']['characters']
prompt = [1, 2] + [chars.get(ch, 5) for ch in q] + [3]
assert len(prompt) + 12 <= 32, 'question too long'

man = json.loads((BASE/'manifest.json').read_text(encoding='utf-8'))
segs = man['segments']
img = (BASE/'image.bin').read_bytes()
u = segs['user.utf8']; p = segs['prompt.tokens.u32']; g = segs['generated.tokens.u32']
prefix = img[:u['offset']]
new = bytearray(prefix)
new += q.encode('utf-8')
new += bytes(align(len(new)) - len(new))
poff = len(new)
new += struct.pack('<%dI' % len(prompt), *prompt)
new += bytes(align(len(new)) - len(new))
goff = len(new)
new += img[g['offset']:]          # generated.tokens + kv_cache + descriptors + operator_scratch

delta_after_prompt = goff - g['offset']
nsegs = {}
for name, s in segs.items():
    if name == 'user.utf8':
        nsegs[name] = dict(offset=u['offset'], size=len(q.encode('utf-8')))
    elif name == 'prompt.tokens.u32':
        nsegs[name] = dict(offset=poff, size=4*len(prompt))
    elif s['offset'] >= g['offset']:
        nsegs[name] = dict(offset=s['offset'] + delta_after_prompt, size=s['size'])
    else:
        nsegs[name] = dict(s)

# header: patch the base header text
h = (BASE/'student_mini_native_image.h').read_text(encoding='utf-8')

def macro(name):
    return re.sub('[^A-Za-z0-9]', '_', name).upper()

for name in ('user.utf8', 'prompt.tokens.u32'):
    m = macro(name)
    h = re.sub(r'(#define COURSE_NANO_SEGMENT_%s_OFFSET )\d+' % m, r'\g<1>%d' % nsegs[name]['offset'], h)
    h = re.sub(r'(#define COURSE_NANO_SEGMENT_%s_SIZE )\d+' % m, r'\g<1>%d' % nsegs[name]['size'], h)
for name, s in segs.items():
    if s['offset'] >= g['offset']:
        m = macro(name)
        h = re.sub(r'(#define COURSE_NANO_SEGMENT_%s_OFFSET )\d+' % m, r'\g<1>%d' % nsegs[name]['offset'], h)
h = re.sub(r'(#define COURSE_NANO_PROMPT_TOKENS )\d+', r'\g<1>%d' % len(prompt), h)

outdir.mkdir(parents=True, exist_ok=True)
(outdir/'image.bin').write_bytes(bytes(new))
(outdir/'student_mini_native_image.h').write_text(h, encoding='utf-8')
(outdir/'question.txt').write_text(q, encoding='utf-8')
(outdir/'prompt_tokens.txt').write_text(' '.join(map(str, prompt)), encoding='utf-8')
print('question', q, 'prompt', prompt, 'image', len(new), 'goff', goff)
