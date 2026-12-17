from pathlib import Path
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
p = Path(ROOT + '/优化最终报告-技术交底书.md')
t = p.read_text(encoding='utf-8')
n = 0
pairs = [
    ("3. GPU 的 **RQ8** 未接（custom 指令只传 32 位）；GPU 门级回放已在最终网表（31 个 diode）上重跑：684 拍 0 失配",
     "3. GPU 的 **RQ8** 未接（custom 指令只传 32 位值）"),
    ("4. GPU 的 **RQ8** 未接（custom 指令只传 32 位值）；GPU **hold** 修复 & 最终门级回放待收尾。",
     "4. GPU 的 **RQ8** 未接（custom 指令只传 32 位值）。"),
    ("2. **优化前整芯片网表** 的 1000 题未跑。",
     "2. **优化前整芯片网表** 的 1000 题未跑（网表在包里，但整芯片门级仿真 45.79M 周期未做）。"),
]
for a, b in pairs:
    if a in t:
        t = t.replace(a, b, 1); n += 1
    else:
        print('MISS:', a[:60])
p.write_text(t, encoding='utf-8')
print('fixed', n)

# count key numbers in both docs
for k in ['1.1083', '0.2684', '2.6283', '0.3881', '1.324', '1.786', '1.178', '1.083', '1.0618',
          '208,604', '684', '130,742', '154,065', '6/6']:
    a = t.count(k)
    r = Path(ROOT + '/cpu/REPORT.md').read_text(encoding='utf-8').count(k)
    print(k, 'submit:', a, 'report:', r)
