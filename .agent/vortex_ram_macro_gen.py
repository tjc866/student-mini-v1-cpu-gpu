# -*- coding: utf-8 -*-
# Generate LEF + minimal LIB for the 5 parameterized Vortex RAM blackboxes,
# and a netlist with the paramod cell types renamed to VX_RAM_A..E.
import re
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
SRC = ROOT + 'sources/third_party/src/vortex/hw/syn/yosys/build_Vortex/out/Vortex_mapped.v'
DST = ROOT + 'gate/pnr/vortex_ramfull.v'

specs = [
 # name, paramod hex, kind, size(w,h), bus pins {pin: width}, scalar-ins {names}
 ('VX_RAM_A', '2e7359fdc66b73aba1b75aa79b56c3f24530e5b9', 'sp', (78.28, 70.00),
    {'addr': 7, 'wren': 8, 'wdata': 64, 'rdata': 64}, ['clk', 'reset', 'read', 'write']),
 ('VX_RAM_B', 'b023a74627f324355c77cd0aa0a6751c32ff7ef1', 'dp', (78.28, 70.00),
    {'raddr': 6, 'waddr': 4, 'wren': 16, 'wdata': 128, 'rdata': 128}, ['clk', 'reset', 'read', 'write']),
 ('VX_RAM_C', 'ae4746eaa5e681f3c098d86b748a628e60d89bda', 'sp', (152.19, 107.80),
    {'addr': 10, 'wren': 4, 'wdata': 32, 'rdata': 32}, ['clk', 'reset', 'read', 'write']),
 ('VX_RAM_D', 'cf0af4cac4fe8670b00d3f31849629bb3ee95b0c', 'sp', (78.47, 42.00),
    {'addr': 8, 'wdata': 512, 'rdata': 32}, ['clk', 'reset', 'read', 'write', 'wren']),
 ('VX_RAM_E', '3370250a62681b1200c6e0a5ebed3d40da551855', 'dp', (74.48, 124.60),
    {'raddr': 6, 'waddr': 8, 'wdata': 20, 'rdata': 80}, ['clk', 'reset', 'read', 'write', 'wren']),
]

# ---------------- LEF ----------------
lef = ['VERSION 5.8 ;', 'BUSBITCHARS "[]" ;', 'DIVIDERCHAR "/" ;', '']
for name, hexs, kind, (W, H), buses, scalars in specs:
    lef.append('MACRO %s' % name)
    lef.append('  CLASS BLOCK ;')
    lef.append('  ORIGIN 0 0 ;')
    lef.append('  SIZE %.2f BY %.2f ;' % (W, H))
    lef.append('  SYMMETRY X Y ;')
    pins = []
    for s in scalars:
        pins.append((s, 1, 'INPUT'))
    for b, n in buses.items():
        d = 'OUTPUT' if b == 'rdata' else 'INPUT'
        pins.append((b, n, d))
    # spread pins along the bottom edge
    npin = 0
    for b, n, d in pins:
        if b == 'rdata':
            continue
        npin += n
    x = 0.5
    step = (W - 1.0) / max(npin, 1)
    for b, n, d in pins:
        dirstr = 'OUTPUT' if b == 'rdata' else 'INPUT'
        for i in range(n):
            pinname = b if n == 1 else '%s[%d]' % (b, i)
            lef.append('  PIN %s' % pinname)
            lef.append('    DIRECTION %s ;' % dirstr)
            if b == 'clk':
                lef.append('    USE CLOCK ;')
            if dirstr == 'OUTPUT':
                ly = H - 0.2
            else:
                ly = 0.0
            lef.append('    PORT')
            lef.append('      LAYER metal2 ;')
            lef.append('        RECT %.3f %.3f %.3f %.3f ;' % (x, ly, x + step * 0.5, ly + 0.2))
            lef.append('    END')
            lef.append('  END %s' % pinname)
            x += step
    lef.append('END %s' % name)
    lef.append('')
lef.append('END LIBRARY')
open(ROOT + 'gate/models/vortex_ram_macros.lef', 'w').write('\n'.join(lef) + '\n')

# ---------------- LIB ----------------
lib = ['library(vortex_ram_macros) {',
       '  technology (cmos);',
       '  delay_model : table_lookup;',
       '  time_unit : "1ns";',
       '  voltage_unit : "1V";',
       '  current_unit : "1uA";',
       '  leakage_power_unit : "1nw";',
       '  nom_process : 1;',
       '  nom_temperature : 25.000;',
       '  nom_voltage : 1.1;',
       '  capacitive_load_unit (1,ff);',
       '  pulling_resistance_unit : "1kohm";',
       '  slew_derate_from_library : 1.000;',
       '  slew_lower_threshold_pct_fall : 20.000;',
       '  slew_upper_threshold_pct_fall : 80.000;',
       '  slew_lower_threshold_pct_rise : 20.000;',
       '  slew_upper_threshold_pct_rise : 80.000;',
       '  input_threshold_pct_fall : 50.000;',
       '  input_threshold_pct_rise : 50.000;',
       '  output_threshold_pct_fall : 50.000;',
       '  output_threshold_pct_rise : 50.000;']
for name, hexs, kind, (W, H), buses, scalars in specs:
    for b, n in buses.items():
        if n > 1:
            lib.append('  type (%s_%s) {' % (name, b.upper()))
            lib.append('    base_type : array ;')
            lib.append('    data_type : bit ;')
            lib.append('    bit_width : %d;' % n)
            lib.append('    bit_from : %d;' % (n - 1))
            lib.append('    bit_to : 0 ;')
            lib.append('    downto : true ;')
            lib.append('  }')
for name, hexs, kind, (W, H), buses, scalars in specs:
    lib.append('  cell(%s) {' % name)
    lib.append('    area : %.3f;' % (W * H))
    for s in scalars:
        lib.append('    pin(%s) { direction : input; }' % s)
    for b, n in buses.items():
        d = 'output' if b == 'rdata' else 'input'
        if n == 1:
            lib.append('    pin(%s) { direction : %s; }' % (b, d))
        else:
            lib.append('    bus(%s) { bus_type : %s_%s; direction : %s; }' % (b, name, b.upper(), d))
    lib.append('  }')
lib.append('}')
open(ROOT + 'gate/models/vortex_ram_macros.lib', 'w').write('\n'.join(lib) + '\n')
print('LEF/LIB written')

# ---------------- netlist rename ----------------
txt = open(SRC, errors='ignore').read()
for name, hexs, kind, size, buses, scalars in specs:
    pat = '\\$paramod$%s\\VX_%s_ram_asic' % (hexs, 'sp' if kind == 'sp' else 'dp')
    n = txt.count(pat)
    txt = txt.replace(pat, name)
    print(name, 'renamed', n)
open(DST, 'w').write(txt)
print('netlist ->', DST)
