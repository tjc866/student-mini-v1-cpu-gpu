from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/gpu_pipe_route.tcl')
t = p.read_text()
if 'setSigType' not in t:
    add = """link_design w8a8_lane
set __blk [ord::get_db_block]
foreach nm {one_ zero_} {
  set __n [$__blk findNet $nm]
  if {$__n != "NULL"} { $__n setSigType SIGNAL }
}
foreach __c {sky130_fd_sc_hd__conb_1/HI sky130_fd_sc_hd__conb_1/LO} {
  if {[catch {insert_tiecells $__c} __e]} { puts "tie $__c failed: $__e" }
}
"""
    t = t.replace('link_design w8a8_lane\n', add, 1)
    p.write_text(t)
    print('patched')
else:
    print('already')
