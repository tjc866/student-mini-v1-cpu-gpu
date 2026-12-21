#!/usr/bin/env python3
"""A3.2 开放问题：用 C 参考模型跑验证集的 8 个问题（不在训练集、不在 12 冻结题）。"""
import ctypes as ct
import json
import re
import sys
from pathlib import Path

ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
sys.path[:0] = [str(ROOT / 'sources'), str(ROOT / 'sources/shared/python')]

# --- 1) 词表：从训练脚本里解析 DOMAINS，不 import torch ---
src = (ROOT / 'sources/scripts/train_student_mini_nano.py').read_text(encoding='utf-8')
i = src.index('DOMAINS = {')
depth = 0
start = i + len('DOMAINS = ')
for j in range(start, len(src)):
    if src[j] == '{':
        depth += 1
    elif src[j] == '}':
        depth -= 1
        if depth == 0:
            end = j + 1
            break
DOMAINS = eval(src[start:end])  # 纯字面量
rows = {split: [dict(domain=d, question=q, answer=row['answer'])
                for d, row in DOMAINS.items() for q in row[split]]
        for split in ('train', 'validation', 'test')}
forbidden = {r['question'] for split in ('validation', 'test') for r in rows[split]}
aug = {}
for r in rows['train']:
    for prefix in ('', '请问', '你好，'):
        for suffix in ('', '？', '呀', '呢', '。'):
            q = prefix + r['question'] + suffix
            if len(q) <= 16 and q not in forbidden:
                aug[q] = dict(r, question=q)
rows['train'] = list(aug.values())
chars = sorted(set(''.join(r['question'] + r['answer']
                           for split in rows.values() for r in split)))
chars = {c: k + 6 for k, c in enumerate(chars)}
id2c = {v: k for k, v in chars.items()}
print('vocab:', len(chars), '+ 6 special')

# --- 2) 权重 ---
PTQ = ROOT / 'sources/build/student-mini/native-nano/876398eac822028468e275044f350988a847429d5c3a2f3aed2be1e74ca47572/ptq.npz'
# litex_contract 里 rom .deepseek_v32 import Status，但 Status 并未使用；
# 包内缺该模块 → 注入一个占位模块
import types
_stub = types.ModuleType('soc_ai_labs.deepseek_v32')
class _Status: pass
_stub.Status = _Status
sys.modules.setdefault('soc_ai_labs.deepseek_v32', _stub)

from soc_ai_labs.student_mini_nano_runtime import MiniNanoRuntime
from scripts.preflight_student_mini_native_nano import (
    compile_library, load_library, Model, Result, model_view)
rt = MiniNanoRuntime.from_npz(PTQ)
lib_path = ROOT / 'gate/logs/preflight_open.so'
compile_library(lib_path)
fn = load_library(lib_path)
model = model_view(rt)

def run(q):
    ids = [1, 2] + [chars[c] for c in q] + [3]
    res = Result()
    rc = fn(ct.byref(model), (ct.c_uint32 * len(ids))(*ids), len(ids), None, ct.byref(res))
    if rc:
        return None, None, f'rc={rc}'
    toks = [int(res.tokens[i]) for i in range(res.count)]
    text = ''.join(id2c.get(t, f'<{t}>') for t in toks)
    return toks, text, None

VAL = ['你好朋友呀', '午安', '请说你的名字', '能介绍你吗',
       '这会儿天气如何', '此刻天气怎样', '请计算1加1', '告诉我一加一']
out = []
for q in VAL:
    toks, text, err = run(q)
    print(f'{q:12s} → {"ERR "+err if err else f"tokens={toks} text={text!r}"}')
    out.append({'question': q, 'tokens': toks, 'text': text, 'error': err})

(ROOT / 'gate/logs/nano-open-questions.json').write_text(
    json.dumps(out, ensure_ascii=False, indent=2))
print('→ gate/logs/nano-open-questions.json')
