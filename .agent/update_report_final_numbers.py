from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/REPORT.md')
t = p.read_text(encoding='utf-8')
t = t.replace('| Setup WNS | **+0.8344 ns（MET）** |', '| Setup WNS | **+0.9357 ns（MET）** |')
t = t.replace('| Hold WNS | **+0.0033 ns（MET）**（异步复位 `rst_ni` 按惯例 false path）|',
              '| Hold WNS | **+0.0066 ns（MET）**（异步复位 `rst_ni` 按惯例 false path）|')
t = t.replace('| 面积 | 130,592 µm²（26%）|', '| 面积 | 130,687 µm²（26%）|')
t = t.replace('**208,604 周期，0 失配**（`gate/out-fix/gatesim.json`）。',
              '**208,604 周期，0 失配**（`gate/out-final2/gatesim.json`；布线后网表 `gate/pnr/unit_pipe5i.v`）。\n\n`verify_all.sh` 6/6 PASS。')
p.write_text(t, encoding='utf-8')
print('report updated')
