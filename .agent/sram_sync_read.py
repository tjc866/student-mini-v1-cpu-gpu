from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/sim_baseline_cut.v')
t = p.read_text()
changed = 0

# --- sram: replace address-register + comb read with data-register (sync read) ---
old = """reg [10:0] sram_adr0;
always @(posedge sys_clk_1) begin
	if (build_soc_coursesimsoc_ram_we[0])
		sram[build_soc_coursesimsoc_ram_adr][7:0] <= build_soc_coursesimsoc_ram_dat_w[7:0];
	if (build_soc_coursesimsoc_ram_we[1])
		sram[build_soc_coursesimsoc_ram_adr][15:8] <= build_soc_coursesimsoc_ram_dat_w[15:8];
	if (build_soc_coursesimsoc_ram_we[2])
		sram[build_soc_coursesimsoc_ram_adr][23:16] <= build_soc_coursesimsoc_ram_dat_w[23:16];
	if (build_soc_coursesimsoc_ram_we[3])
		sram[build_soc_coursesimsoc_ram_adr][31:24] <= build_soc_coursesimsoc_ram_dat_w[31:24];
	sram_adr0 <= build_soc_coursesimsoc_ram_adr;
end
assign build_soc_coursesimsoc_ram_dat_r = sram[sram_adr0];"""
new = """reg [10:0] sram_adr0;
reg [31:0] sram_dat_r;
always @(posedge sys_clk_1) begin
	if (build_soc_coursesimsoc_ram_we[0])
		sram[build_soc_coursesimsoc_ram_adr][7:0] <= build_soc_coursesimsoc_ram_dat_w[7:0];
	if (build_soc_coursesimsoc_ram_we[1])
		sram[build_soc_coursesimsoc_ram_adr][15:8] <= build_soc_coursesimsoc_ram_dat_w[15:8];
	if (build_soc_coursesimsoc_ram_we[2])
		sram[build_soc_coursesimsoc_ram_adr][23:16] <= build_soc_coursesimsoc_ram_dat_w[23:16];
	if (build_soc_coursesimsoc_ram_we[3])
		sram[build_soc_coursesimsoc_ram_adr][31:24] <= build_soc_coursesimsoc_ram_dat_w[31:24];
	sram_adr0 <= build_soc_coursesimsoc_ram_adr;
	sram_dat_r <= sram[build_soc_coursesimsoc_ram_adr];
end
assign build_soc_coursesimsoc_ram_dat_r = sram_dat_r;"""
if old in t:
    t = t.replace(old, new, 1)
    changed += 1
else:
    print('MISS sram block')

p.write_text(t)
print('changed', changed)
