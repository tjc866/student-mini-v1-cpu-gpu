from pathlib import Path
root = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/pnr')
for tcl, rpt in [('pipeline_route_i.tcl', 'antenna_pipe5i.rpt'),
                 ('gpu_pipe_route.tcl', 'antenna_gpupipe.rpt')]:
    p = root / tcl
    t = p.read_text()
    if 'check_antennas' not in t:
        old = 'report_design_area'
        new = ('check_antennas -verbose -report_file ' + str(root / rpt) + '\nreport_design_area')
        assert old in t
        t = t.replace(old, new, 1)
        p.write_text(t)
        print('patched', tcl)
    else:
        print('already', tcl)
