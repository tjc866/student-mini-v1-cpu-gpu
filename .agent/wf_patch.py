import re
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/sim_baseline_cut.v')
t = p.read_text()
n = 0

# --- 1) quad memories: byte-wise write-first forwarding on the data register ---
for g in range(4):
    # read addresses/we are the shared data_port; find the quad block
    pat = re.compile(
        r"reg \[31:0\] data_mem_quad%d\[0:511\];\n"
        r"reg \[31:0\] data_mem_quad%d_dat_r;\n"
        r"always @\(posedge sys_clk_1\) begin\n" % (g, g))
    m = pat.search(t)
    if not m:
        print('quad', g, 'not found'); continue
    start = m.start()
    end = t.find('end\n', m.end())
    block = t[start:end]
    # collect lane info: if (we[idx]) quad[adr][pos+7:pos] <= data_port_dat_w[hi:lo];
    lanes = re.findall(r"if \(build_soc_coursesimsoc_data_port_we\[(\d+)\]\)\n"
                       r"\t\tdata_mem_quad%d\[build_soc_coursesimsoc_data_port_adr\]\[(\d+):(\d+)\] "
                       r"<= build_soc_coursesimsoc_data_port_dat_w\[(\d+):(\d+)\];" % g, block)
    if len(lanes) != 4:
        print('quad', g, 'lanes', len(lanes)); continue
    wf = []
    for (we, qhi, qlo, dhi, dlo) in lanes:
        wf.append(f"\t\t(build_soc_coursesimsoc_data_port_we[{we}]) ? build_soc_coursesimsoc_data_port_dat_w[{dhi}:{dlo}] : data_mem_quad{g}[build_soc_coursesimsoc_data_port_adr][{qhi}:{qlo}]")
    newline = "\tdata_mem_quad%d_dat_r <= {\n\t\t%s };\n" % (g, ",\n".join(wf))
    # replace the plain read line
    plain = f"\tdata_mem_quad{g}_dat_r <= data_mem_quad{g}[build_soc_coursesimsoc_data_port_adr];\n"
    if plain in t:
        t = t.replace(plain, newline, 1)
        n += 1
    else:
        print('quad', g, 'plain read not found')

# --- 2) tag_mem: write-first forwarding ---
m = re.search(r"reg \[8:0\] tag_mem_adr0;.*?assign build_soc_coursesimsoc_tag_port_dat_r = .*?;\n", t, re.S)
# current form after transforms: reg [21:0] tag_mem_dat_r; ... tag_mem_dat_r <= tag_mem[...]; assign ... = tag_mem_dat_r;
old = "\ttag_mem_dat_r <= tag_mem[build_soc_coursesimsoc_tag_port_adr];\n"
new = ("\ttag_mem_dat_r <= (build_soc_coursesimsoc_tag_port_we) ? "
       "build_soc_coursesimsoc_tag_port_dat_w : tag_mem[build_soc_coursesimsoc_tag_port_adr];\n")
if old in t:
    t = t.replace(old, new, 1)
    n += 1
else:
    print('tag_mem read not found')

# --- 3) sram halves: byte-wise write-first on the data registers ---
for half, sel in ((0, '!'), (1, '')):
    mem = 'sram' if half == 0 else 'sram_1'
    dat = 'sram_dat_r' if half == 0 else 'sram_1_dat_r'
    old = f"\t{dat} <= {mem}[build_soc_coursesimsoc_ram_adr[9:0]];\n"
    parts = []
    for b in range(4):
        hi, lo = b * 8 + 7, b * 8
        parts.append(f"\t\t(build_soc_coursesimsoc_ram_we[{b}] && {sel}build_soc_coursesimsoc_ram_adr[10]) ? "
                     f"build_soc_coursesimsoc_ram_dat_w[{hi}:{lo}] : {mem}[build_soc_coursesimsoc_ram_adr[9:0]][{hi}:{lo}]")
    new = f"\t{dat} <= {{\n" + ",\n".join(parts) + " };\n"
    if old in t:
        t = t.replace(old, new, 1)
        n += 1
    else:
        print('sram half', half, 'read not found')

p.write_text(t)
print('write-first patches applied:', n)
