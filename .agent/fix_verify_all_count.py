# -*- coding: utf-8 -*-
# verify_all.sh: the expected MANIFEST mismatch count is now 8 (student_mini_gatesim.py changed
# on 2026-12-18 for the escaped-bus / init-list compiler fixes).
import io
p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/verify_all.sh'
s = io.open(p, encoding='utf-8').read()
s = s.replace('# 注意：7 个文件是我们有意改过的（q22_requantize_int8.sv / gatesim.cpp 等），MANIFEST 会报这 7 处',
              '# 注意：8 个文件是我们有意改过的（q22_requantize_int8.sv / gatesim.cpp / student_mini_gatesim.py 等），MANIFEST 会报这 8 处')
s = s.replace('if [ "$n" -eq 7 ]; then', 'if [ "$n" -eq 8 ]; then')
s = s.replace('echo "PASS: verify_release（7 处是我们有意改的文件，见 REPORT §6.2g）"',
              'echo "PASS: verify_release（8 处是我们有意改的文件，见 REPORT §6.2g）"')
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
