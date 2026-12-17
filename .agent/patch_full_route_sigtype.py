from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr/full_route.tcl')
t = p.read_text()
if 'setSigType' not in t:
    anchor = 'link_design sim\n'
    fix = (anchor +
           '\nset __blk [ord::get_db_block]\n'
           'foreach nm {one_ zero_} {\n'
           '  set __n [$__blk findNet $nm]\n'
           '  if {$__n != "NULL"} { $__n setSigType SIGNAL }\n'
           '}\n')
    t = t.replace(anchor, fix, 1)
    p.write_text(t)
    print('sigtype fix added')
else:
    print('already')
