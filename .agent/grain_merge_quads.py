import re
from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/sim_baseline_cut.v')
t = p.read_text()

blk = re.compile(
    r"// Memory data_mem_grain(\d+): 512-words x 8-bit\n"
    r"//-+\n"
    r"// Port 0 \| Read: Sync  \| Write: Sync \| Mode: Write-First \| Write-Granularity: 8 \n"
    r"reg \[7:0\] data_mem_grain\1\[0:511\];\n"
    r"reg \[7:0\] data_mem_grain\1_dat_r;\n"
    r"always @\(posedge sys_clk_1\) begin\n"
    r"\tif \(build_soc_coursesimsoc_data_port_we\[(\d+)\]\)\n"
    r"\t\tdata_mem_grain\1\[build_soc_coursesimsoc_data_port_adr\] <= build_soc_coursesimsoc_data_port_dat_w\[(\d+):(\d+)\];\n"
    r"\tdata_mem_grain\1_dat_r <= data_mem_grain\1\[build_soc_coursesimsoc_data_port_adr\];\n"
    r"end\n"
    r"assign build_soc_coursesimsoc_data_port_dat_r\[(\d+):(\d+)\] = data_mem_grain\1_dat_r;\n")

matches = list(blk.finditer(t))
print('grain blocks found:', len(matches))
if len(matches) != 16:
    raise SystemExit('expected 16 grain blocks')

groups = {}
for m in matches:
    idx = int(m.group(1))
    groups.setdefault(idx // 4, []).append(m)

new_blocks = []
for g in sorted(groups):
    lanes = sorted(groups[g], key=lambda m: int(m.group(1)))
    body = []
    assigns = []
    for m in lanes:
        idx = int(m.group(1)); we = int(m.group(2))
        hi, lo = int(m.group(3)), int(m.group(4))
        ohi, olo = int(m.group(5)), int(m.group(6))
        pos = hi % 32
        body.append(f"\tif (build_soc_coursesimsoc_data_port_we[{we}])\n"
                    f"\t\tdata_mem_quad{g}[build_soc_coursesimsoc_data_port_adr][{pos+7}:{pos}] <= build_soc_coursesimsoc_data_port_dat_w[{hi}:{lo}];\n")
        assigns.append(f"assign build_soc_coursesimsoc_data_port_dat_r[{ohi}:{olo}] = data_mem_quad{g}_dat_r[{pos+7}:{pos}];\n")
    gtxt = (f"// Memory data_mem_quad{g}: 512-words x 32-bit\n"
            f"//------------------------------------------------------------------------------\n"
            f"// Port 0 | Read: Sync  | Write: Sync | Mode: Write-First | Write-Granularity: 8 \n"
            f"reg [31:0] data_mem_quad{g}[0:511];\n"
            f"reg [31:0] data_mem_quad{g}_dat_r;\n"
            f"always @(posedge sys_clk_1) begin\n"
            + "".join(body) +
            f"\tdata_mem_quad{g}_dat_r <= data_mem_quad{g}[build_soc_coursesimsoc_data_port_adr];\n"
            f"end\n" + "".join(assigns) + "\n")
    new_blocks.append(gtxt)

out = t
first_start = matches[0].start()
for m in sorted(matches, key=lambda m: -m.start()):
    out = out[:m.start()] + out[m.end():]
out = out[:first_start] + "".join(new_blocks) + out[first_start:]
p.write_text(out)
print('merged into', len(new_blocks), 'quad blocks')
