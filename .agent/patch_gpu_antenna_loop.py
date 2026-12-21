from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/gpu_pipe_route.tcl')
t = p.read_text()
old = """set __ant0 [check_antennas -verbose -report_file /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt]
puts "ANTENNA0=$__ant0"
if {$__ant0 > 0} {
  repair_antennas sky130_fd_sc_hd__diode_2 -allow_congestion
  detailed_route -output_drc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_gpupipe.rpt -droute_end_iter 30
  estimate_parasitics -global_routing
  set __ant1 [check_antennas -verbose -report_file /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt]
  puts "ANTENNA1=$__ant1"
}"""
new = """set __ant0 [check_antennas -verbose -report_file /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt]
puts "ANTENNA0=$__ant0"
set __ant $__ant0
for {set __k 0} {$__k < 4 && $__ant > 0} {incr __k} {
  repair_antennas sky130_fd_sc_hd__diode_2 -iterations 5 -allow_congestion
  detailed_route -output_drc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_gpupipe.rpt -droute_end_iter 30
  estimate_parasitics -global_routing
  set __ant [check_antennas -verbose -report_file /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt]
  puts "ANTENNA_ROUND=$__k rest=$__ant"
}"""
assert old in t
t = t.replace(old, new, 1)
p.write_text(t)
print('gpu tcl: antenna repair loop (up to 4 rounds)')
