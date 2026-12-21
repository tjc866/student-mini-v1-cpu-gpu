#!/usr/bin/env python3
"""A3.2 开放问题：用 C 参考模型（学生 mini Nano 的规范化实现）跑验证集问题。

验证集 8 题：你好朋友呀 / 午安 / 请说你的名字 / 能介绍你吗 /
            这会儿天气如何 / 此刻天气怎样 / 请计算1加1 / 告诉我一加一
这些题**不在训练集**，也**不在 12 道冻结题**里 → 真正的开放问题。
"""
import ctypes as ct
import json
import sys
from pathlib import Path

ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
sys.path[:0] = [str(ROOT / 'sources'), str(ROOT / 'sources/shared/python')]

# 词表（从训练脚本重建）
from scripts.train_student_mini_nano import dataset
tok, _ = dataset()
chars = tok['characters']
id2c = {v: k for k, v in chars.items()}

# 候选权重
cand = None
for p in sorted((ROOT / 'build').rglob('candidate.json')):
    cand = p
    break
print('candidate:', cand)

from soc_ai_labs.student_mini_nano_runtime import MiniNanoRuntime
rt = MiniNanoRuntime(cand)
print('runtime loaded')

from scripts.preflight_student_mini_native_nano import (compile_library,
    load_library, Model, Result, TENSORS)
lib_path = ROOT / 'gate/logs/preflight_open.so'
compile_library(lib_path)
fn = load_library(lib_path)

# 取 int8 权重 + scale（与 preflight 一致）
import numpy as np
model = Model()
keep = []
for i, name in enumerate(TENSORS):
    arr, scale = rt.tensor(name) if hasattr(rt, 'tensor') else (None, None)
    if arr is None:
        raise RuntimeError(f'no tensor {name}')
    a = np.ascontiguousarray(arr, dtype=np.int8)
    keep.append(a)
    model.weight[i] = a.ctypes.data_as(ct.POINTER(ct.c_int8))
    model.scale[i] = float(scale)

def run(question):
    ids = [1, 2] + [chars[c] for c in question] + [3]
    prompt = (ct.c_uint32 * len(ids))(*ids)
    res = Result()
    rc = fn(ct.byref(model), prompt, len(ids), None, ct.byref(res))
    toks = [int(res.tokens[i]) for i in range(res.count)]
    text = ''.join(id2c.get(t, f'<{t}>') for t in toks)
    return rc, toks, text

VAL = ['你好朋友呀', '午安', '请说你的名字', '能介绍你吗',
       '这会儿天气如何', '此刻天气怎样', '请计算1加1', '告诉我一加一']
out = []
for q in VAL:
    try:
        rc, toks, text = run(q)
        print(f'{q:12s} → rc={rc} tokens={toks} text={text!r}')
        out.append({'question': q, 'rc': rc, 'tokens': toks, 'text': text})
    except Exception as e:
        print(f'{q}: ERROR {e}')
        out.append({'question': q, 'error': str(e)})

(ROOT / 'gate/logs/nano-open-questions.json').write_text(
    json.dumps(out, ensure_ascii=False, indent=2))
print('→ gate/logs/nano-open-questions.json')
