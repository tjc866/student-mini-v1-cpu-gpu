import re
from pathlib import Path

root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
synth = (root / 'gate/soc/soc_baseline_synth_clean.v').read_text()
pnr_path = root / 'gate/pnr/unit_full.v'
pnr = pnr_path.read_text()

MACRO = 'vortex_sp_32x1024_w4'

def parse_instances(text):
    """Return {instname: [(pin, connection_text), ...]} for macro instances."""
    out = {}
    for m in re.finditer(re.escape(MACRO) + r'\s+(\S+)\s*\(', text):
        inst = m.group(1).lstrip('\\')
        i = m.end()
        # scan to matching ');' tracking paren/brace depth
        depth = 1
        j = i
        while j < len(text) and depth > 0:
            c = text[j]
            if c in '({':
                depth += 1
            elif c in ')}':
                depth -= 1
            j += 1
        body = text[i:j]  # inside the outer parens
        # strip trailing ';'
        pins = parse_pins(body)
        out[inst] = pins
    return out

def parse_pins(body):
    pins = []
    i = 0
    n = len(body)
    while i < n:
        m = re.compile(r'\.(\w+)\s*\(').search(body, i)
        if not m:
            break
        pin = m.group(1)
        k = m.end()
        depth = 1
        j = k
        while j < n and depth > 0:
            c = body[j]
            if c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
            j += 1
        conn = body[k:j-1]
        pins.append((pin, conn))
        i = j
    return pins

s_inst = parse_instances(synth)
p_inst = parse_instances(pnr)
print('synth macros:', len(s_inst), 'pnr macros:', len(p_inst))

fixed = 0
missing = 0
out_text = pnr
for inst, pins in p_inst.items():
    if inst not in s_inst:
        print('no synth counterpart for', inst); continue
    s_pins = dict(s_inst[inst])
    for pin, conn in pins:
        if re.fullmatch(r'\s*_NC\d+\s*', conn) or '_NC' in conn:
            repl = s_pins.get(pin)
            if repl is None:
                missing += 1
                continue
            old = f'.{pin}({conn})'
            new = f'.{pin}({repl})'
            if old in out_text:
                out_text = out_text.replace(old, new, 1)
                fixed += 1
            else:
                missing += 1
print('fixed pins:', fixed, 'missing:', missing)
# restore the constant-net drivers lost by the OpenROAD netlist writer
if "assign one_ = 1'h1;" not in out_text:
    out_text = out_text.replace('endmodule', "  assign one_ = 1'h1;\n  assign zero_ = 1'h0;\nendmodule", 1)
    print('added one_/zero_ assigns')
p = root / 'gate/pnr/unit_full_fixed.v'
p.write_text(out_text)
print('wrote', p, len(out_text))
