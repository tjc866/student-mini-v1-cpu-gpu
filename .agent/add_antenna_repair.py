from pathlib import Path
root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr')

specs = [
    ('pipeline_route_i.tcl', 'PIPE5I', 'pipe5i'),
    ('gpu_pipe_route.tcl', 'GPUPIPE', 'gpupipe'),
]
for tcl, tag, short in specs:
    p = root / tcl
    t = p.read_text()
    if 'repair_antennas' in t:
        print('already', tcl); continue
    # 现有尾部：detailed_route ... 然后 estimate_parasitics / report_checks / write_verilog / check_antennas / report_design_area
    import re
    # 找到 detailed_route 行的位置
    i = t.index('detailed_route -output_drc')
    j = t.index('report_design_area')
    drc = f'/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/drc_{short}.rpt'
    rpt = f'/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/antenna_{short}.rpt'
    tmax = f'/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_{short}_max.rpt'
    tmin = f'/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_{short}_min.rpt'
    net = f'/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/unit_{short}.v'
    new = f'''detailed_route -output_drc {drc} -droute_end_iter 30
estimate_parasitics -global_routing
set __ant0 [check_antennas -verbose -report_file {rpt}]
puts "ANTENNA0=$__ant0"
if {{$__ant0 > 0}} {{
  repair_antennas sky130_fd_sc_hd__diode_2 -allow_congestion
  detailed_route -output_drc {drc} -droute_end_iter 30
  estimate_parasitics -global_routing
  set __ant1 [check_antennas -verbose -report_file {rpt}]
  puts "ANTENNA1=$__ant1"
}}
report_checks -path_delay max -digits 4 > {tmax}
report_checks -path_delay min -digits 4 > {tmin}
write_verilog {net}
'''
    t = t[:i] + new + t[j:]
    p.write_text(t)
    print('patched', tcl)
