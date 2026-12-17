import re
from pathlib import Path
src = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/full_route.tcl')
dst = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/full_netlist.tcl')
t = src.read_text()
# cut everything from detailed_route onwards, then append reports + write_verilog + exit
i = t.index('detailed_route')
head = t[:i]
tail = '''estimate_parasitics -global_routing
report_checks -path_delay max -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_full_max.rpt
report_checks -path_delay min -digits 4 > /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/timing_full_min.rpt
write_verilog /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/unit_full.v
report_design_area
puts "FULL_NETLIST_DONE"
exit
'''
dst.write_text(head + tail)
print('full_netlist.tcl written')
