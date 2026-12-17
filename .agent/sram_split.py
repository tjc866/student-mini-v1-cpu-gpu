from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/soc/sim_baseline_cut.v')
t = p.read_text()

old = """reg [31:0] sram[0:2047];
initial begin
	$readmemh("sim_sram.init", sram);
end
reg [10:0] sram_adr0;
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

new = """reg [31:0] sram[0:1023];
reg [31:0] sram_1[0:1023];
reg [10:0] sram_adr0;
reg [31:0] sram_dat_r;
reg [31:0] sram_1_dat_r;
reg sram_sel_r;
always @(posedge sys_clk_1) begin
	if (build_soc_coursesimsoc_ram_we[0] && !build_soc_coursesimsoc_ram_adr[10])
		sram[build_soc_coursesimsoc_ram_adr[9:0]][7:0] <= build_soc_coursesimsoc_ram_dat_w[7:0];
	if (build_soc_coursesimsoc_ram_we[1] && !build_soc_coursesimsoc_ram_adr[10])
		sram[build_soc_coursesimsoc_ram_adr[9:0]][15:8] <= build_soc_coursesimsoc_ram_dat_w[15:8];
	if (build_soc_coursesimsoc_ram_we[2] && !build_soc_coursesimsoc_ram_adr[10])
		sram[build_soc_coursesimsoc_ram_adr[9:0]][23:16] <= build_soc_coursesimsoc_ram_dat_w[23:16];
	if (build_soc_coursesimsoc_ram_we[3] && !build_soc_coursesimsoc_ram_adr[10])
		sram[build_soc_coursesimsoc_ram_adr[9:0]][31:24] <= build_soc_coursesimsoc_ram_dat_w[31:24];
	if (build_soc_coursesimsoc_ram_we[0] && build_soc_coursesimsoc_ram_adr[10])
		sram_1[build_soc_coursesimsoc_ram_adr[9:0]][7:0] <= build_soc_coursesimsoc_ram_dat_w[7:0];
	if (build_soc_coursesimsoc_ram_we[1] && build_soc_coursesimsoc_ram_adr[10])
		sram_1[build_soc_coursesimsoc_ram_adr[9:0]][15:8] <= build_soc_coursesimsoc_ram_dat_w[15:8];
	if (build_soc_coursesimsoc_ram_we[2] && build_soc_coursesimsoc_ram_adr[10])
		sram_1[build_soc_coursesimsoc_ram_adr[9:0]][23:16] <= build_soc_coursesimsoc_ram_dat_w[23:16];
	if (build_soc_coursesimsoc_ram_we[3] && build_soc_coursesimsoc_ram_adr[10])
		sram_1[build_soc_coursesimsoc_ram_adr[9:0]][31:24] <= build_soc_coursesimsoc_ram_dat_w[31:24];
	sram_adr0 <= build_soc_coursesimsoc_ram_adr;
	sram_dat_r <= sram[build_soc_coursesimsoc_ram_adr[9:0]];
	sram_1_dat_r <= sram_1[build_soc_coursesimsoc_ram_adr[9:0]];
	sram_sel_r <= build_soc_coursesimsoc_ram_adr[10];
end
assign build_soc_coursesimsoc_ram_dat_r = sram_sel_r ? sram_1_dat_r : sram_dat_r;"""

if old in t:
    t = t.replace(old, new, 1)
    p.write_text(t)
    print('sram split applied')
else:
    print('MISS sram block')
