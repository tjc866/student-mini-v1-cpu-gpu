import re
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/sim_baseline_cut.v')
t = p.read_text()
n = 0

# generic LiteX "registered address + combinational read" -> "data register" (equivalent: same edge semantics)
pat = re.compile(
    r"(reg \[(\d+):0\] (\w+)\[0:(\d+)\];\n)"
    r"reg \[\d+:0\] (\w+)_adr0;\n"
    r"always @\(posedge sys_clk_1\) begin\n"
    r"(.*?)"
    r"\t\5_adr0 <= (\w+);\n"
    r"end\n"
    r"assign (.*?) = \5\[\5_adr0\];\n",
    re.S)

def repl(m):
    global n
    w = int(m.group(2)) + 1
    mem = m.group(3)
    body = m.group(6)
    addr = m.group(7)
    lhs = m.group(8)
    n += 1
    return (f"{m.group(1)}"
            f"reg [{w-1}:0] {mem}_dat_r;\n"
            f"always @(posedge sys_clk_1) begin\n"
            f"{body}"
            f"\t{mem}_dat_r <= {mem}[{addr}];\n"
            f"end\n"
            f"assign {lhs} = {mem}_dat_r;\n")

out = pat.sub(repl, t)
print('transformed blocks:', n)
if n == 0:
    raise SystemExit('no blocks matched')
p.write_text(out)
