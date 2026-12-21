from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/verify_all.sh')
t = p.read_text(encoding='utf-8')
t = t.replace('6 个文件是我们有意改过的（q22_requantize_int8.sv 等），MANIFEST 会报这 6 处',
              '7 个文件是我们有意改过的（q22_requantize_int8.sv / gatesim.cpp 等），MANIFEST 会报这 7 处')
t = t.replace('  if [ "$n" -eq 6 ]; then', '  if [ "$n" -eq 7 ]; then')
t = t.replace('PASS: verify_release（6 处是我们有意改的文件，见 REPORT §6.2g）',
              'PASS: verify_release（7 处是我们有意改的文件，见 REPORT §6.2g）')
p.write_text(t, encoding='utf-8')
print('verify_all.sh updated')
