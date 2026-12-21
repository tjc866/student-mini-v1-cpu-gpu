from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/gpu_pipe_route.tcl')
t = p.read_text()
if 'ANTENNA_AFTER_HOLD' in t:
    print('already'); raise SystemExit
old = '''report_checks -path_delay max -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_gpupipe_max.rpt'''
new = '''repair_timing -hold
detailed_placement
global_route
detailed_route -output_drc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_gpupipe.rpt -droute_end_iter 30
estimate_parasitics -global_routing
set __antH [check_antennas -verbose -report_file /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt]
puts "ANTENNA_AFTER_HOLD=$__antH"
set __ant $__antH
for {set __k 0} {$__k < 3 && $__ant > 0} {incr __k} {
  repair_antennas sky130_fd_sc_hd__diode_2 -iterations 5 -allow_congestion
  detailed_route -output_drc /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_gpupipe.rpt -droute_end_iter 30
  estimate_parasitics -global_routing
  set __ant [check_antennas -verbose -report_file /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_gpupipe.rpt]
  puts "ANTENNA_H_ROUND=$__k rest=$__ant"
}
report_checks -path_delay max -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_gpupipe_max.rpt'''
assert old in t
t = t.replace(old, new, 1)
p.write_text(t)
print('gpu tcl: hold repair + antenna recheck after antenna loop')
