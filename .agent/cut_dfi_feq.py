import re
from pathlib import Path
ROOT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu')
FEQ = ROOT / 'sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/soc/gateware/sim.v'
src = FEQ.read_text()
PREFIX = 'build_soc_coursesimsoc_dfi_p0_'
DFI_INPUTS = {'rddata': 128, 'rddata_valid': 1}

out = src
ports = []
for suffix, width in DFI_INPUTS.items():
    name = PREFIX + suffix
    span = f'[{width-1}:0] ' if width > 1 else ''
    declaration = rf'^wire\s*(?:\[{width-1}:0\]\s*)?{name};\s*$'
    out, count = re.subn(declaration, '', out, flags=re.M)
    if count != 1:
        raise ValueError('declaration count ' + str(count) + ' for ' + name)
    driver = rf'^assign\s+\{{{name}\}}\s*=\s*build_soc_coursesimsoc_new_banks_read(?:_data)?3;\s*$'
    out, count = re.subn(driver, '', out, flags=re.M)
    if count != 1:
        raise ValueError('driver count ' + str(count) + ' for ' + name)
    ports.append(f'    input wire {span}{name},')
out, count = re.subn(r'^module sim \(\s*$', 'module sim (\n' + '\n'.join(ports), out, flags=re.M)
if count != 1:
    raise ValueError('top header count ' + str(count))
(ROOT / 'gate/soc/sim_baseline_cut.v').write_text(out)
print('written', len(out))
