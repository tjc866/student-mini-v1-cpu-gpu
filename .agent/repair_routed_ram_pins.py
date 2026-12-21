# -*- coding: utf-8 -*-
# OpenROAD's Verilog reader drops range part-selects of escaped buses
# (\name [hi:lo]) -> those 41 RAM pin connections became _NC in the routed netlist.
# Restore the pin connection text from the pre-route netlist (same instance name/pin).
import re

ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
pre = open(ROOT + 'gate/pnr/vortex_ramfull.v', errors='ignore').read()
routed_path = ROOT + 'gate/pnr/vortex_ramfull_routed.v'
routed = open(routed_path, errors='ignore').read()

def inst_iter(txt):
    for m in re.finditer(r'\n[ \t]*(VX_RAM_[A-E])\s+\\?([^\s(]+)\s*\(', txt):
        start = m.start()
        # find matching ');' — scan parens
        i = txt.index('(', m.end() - 1)
        depth = 0
        j = i
        while j < len(txt):
            if txt[j] == '(':
                depth += 1
            elif txt[j] == ')':
                depth -= 1
                if depth == 0:
                    break
            j += 1
        yield m.group(1), m.group(2), start, j + 2, txt[m.end():j]

def pin_text(block, pin):
    m = re.search(r'\.' + pin + r'\s*\(', block)
    if not m:
        return None
    i = m.end() - 1
    depth = 0
    j = i
    while j < len(block):
        if block[j] == '(':
            depth += 1
        elif block[j] == ')':
            depth -= 1
            if depth == 0:
                break
        j += 1
    return block[i:j + 1]

# original pin text by (inst name, pin)
orig = {}
pre_blocks = {}
for cell, name, s, e, block in inst_iter(pre):
    pre_blocks[name] = (cell, block)
    for p in ('waddr', 'wdata', 'raddr', 'addr', 'rdata', 'wren', 'clk', 'reset', 'read', 'write'):
        t = pin_text(block, p)
        if t is not None:
            orig[(name, p)] = t

out = []
pos = 0
fixed = 0
added = 0
for cell, name, s, e, block in inst_iter(routed):
    out.append(routed[pos:s])
    nb = block
    # 1) restore pins whose connection was dropped to _NC.. by OpenROAD
    for p in ('waddr', 'wdata', 'raddr', 'addr', 'rdata', 'wren', 'clk', 'reset', 'read', 'write'):
        cur = pin_text(nb, p)
        if cur is None or '_NC' not in cur:
            continue
        t = orig.get((name, p))
        if t is None:
            print('WARN no original for', name[-40:], p)
            continue
        nb = nb[:nb.index(cur)] + t + nb[nb.index(cur) + len(cur):]
        fixed += 1
    # 2) restore pins OpenROAD dropped entirely (VX_RAM_E has no .wren in the routed netlist)
    for p in ('waddr', 'wdata', 'raddr', 'addr', 'rdata', 'wren', 'clk', 'reset', 'read', 'write'):
        if pin_text(nb, p) is not None:
            continue
        t = orig.get((name, p))
        if t is None:
            continue
        nb = nb.rstrip() + ',\n    .' + p + t + '\n  '
        added += 1
    out.append(routed[s:e].replace(block, nb))
    pos = e
out.append(routed[pos:])
new = ''.join(out)
print('fixed', fixed, 'added', added, 'pin connections; size', len(routed), '->', len(new))
open(ROOT + 'gate/pnr/vortex_ramfull_routed_fix.v', 'w').write(new)
