# -*- coding: utf-8 -*-
# Generate the report's figures (SVG, one message per figure) into cpu/figures/.
from pathlib import Path
OUT = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/cpu/figures')
OUT.mkdir(parents=True, exist_ok=True)
FONT = 'font-family="DejaVu Sans, Arial, sans-serif"'
W, H = 760, 430


def head(title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="#ffffff"/>'
            f'<text x="{W/2}" y="28" text-anchor="middle" {FONT} font-size="17" font-weight="bold">{title}</text>')


def tail(note):
    return (f'<text x="40" y="{H-14}" {FONT} font-size="13" fill="#333">{note}</text>'
            f'</svg>')


def grouped_bars(fname, title, labels, base, opt, ymax, unit, note, fmt='{:.2f}'):
    x0, y0, pw, ph = 90, 70, 620, 270
    ybase = y0 + ph
    s = [head(title)]
    # y axis
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{ybase}" stroke="#444" stroke-width="1.5"/>')
    s.append(f'<line x1="{x0}" y1="{ybase}" x2="{x0+pw}" y2="{ybase}" stroke="#444" stroke-width="1.5"/>')
    for k in range(0, 5):
        v = ymax * k / 4
        y = ybase - v / ymax * ph
        s.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+pw}" y2="{y:.1f}" stroke="#e2e2e2"/>')
        s.append(f'<text x="{x0-8}" y="{y+4:.1f}" text-anchor="end" {FONT} font-size="12" fill="#555">{fmt.format(v)}</text>')
    s.append(f'<text x="18" y="{y0+ph/2}" transform="rotate(-90 18 {y0+ph/2})" text-anchor="middle" {FONT} font-size="12" fill="#555">{unit}</text>')
    n = len(labels)
    gw = pw / n
    bw = min(70, gw / 3.2)
    for i, lab in enumerate(labels):
        cx = x0 + (i + 0.5) * gw
        for j, (val, col) in enumerate(((base[i], '#9aa5b1'), (opt[i], '#2f6fed'))):
            bx = cx - bw - 4 + j * (bw + 8)
            bh = val / ymax * ph
            s.append(f'<rect x="{bx:.1f}" y="{ybase-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{col}"/>')
            s.append(f'<text x="{bx+bw/2:.1f}" y="{ybase-bh-6:.1f}" text-anchor="middle" {FONT} font-size="12">{fmt.format(val)}</text>')
        s.append(f'<text x="{cx:.1f}" y="{ybase+20}" text-anchor="middle" {FONT} font-size="13">{lab}</text>')
    # legend
    s.append(f'<rect x="{x0+pw-170}" y="{y0-34}" width="14" height="12" fill="#9aa5b1"/>'
             f'<text x="{x0+pw-150}" y="{y0-24}" {FONT} font-size="12">基线</text>')
    s.append(f'<rect x="{x0+pw-95}" y="{y0-34}" width="14" height="12" fill="#2f6fed"/>'
             f'<text x="{x0+pw-75}" y="{y0-24}" {FONT} font-size="12">优化后</text>')
    s.append(tail(note))
    (OUT / fname).write_text('\n'.join(s))


# 图 1: CPU 1000 题周期
grouped_bars('fig1.svg',
             '图 1  CPU 1000 题周期 (M cycles)：提速全部来自 P3',
             ['P1', 'P2', 'P3'], [7.844, 12.600, 25.342], [7.782, 12.598, 14.191], 28.0, 'M cycles',
             '总 45.79M→34.57M (1.324×)；P3 25.34M→14.19M (1.786×)；P1 1.008×、P2 1.000×（没接硬件，对照）')

# 图 3: 单元级签核 WNS（单序列）
def single_bars(fname, title, labels, vals, ymax, unit, note):
    x0, y0, pw, ph = 90, 70, 620, 270
    ybase = y0 + ph
    s = [head(title)]
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{ybase}" stroke="#444" stroke-width="1.5"/>')
    s.append(f'<line x1="{x0}" y1="{ybase}" x2="{x0+pw}" y2="{ybase}" stroke="#444" stroke-width="1.5"/>')
    for k in range(0, 5):
        v = ymax * k / 4
        y = ybase - v / ymax * ph
        s.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+pw}" y2="{y:.1f}" stroke="#e2e2e2"/>')
        s.append(f'<text x="{x0-8}" y="{y+4:.1f}" text-anchor="end" {FONT} font-size="12" fill="#555">{v:.2f}</text>')
    n = len(labels); gw = pw / n; bw = min(90, gw / 2)
    for i, (lab, v) in enumerate(zip(labels, vals)):
        cx = x0 + (i + 0.5) * gw
        bh = v / ymax * ph
        s.append(f'<rect x="{cx-bw/2:.1f}" y="{ybase-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="#2f6fed"/>')
        s.append(f'<text x="{cx:.1f}" y="{ybase-bh-6:.1f}" text-anchor="middle" {FONT} font-size="13">+{v:.4f}</text>')
        s.append(f'<text x="{cx:.1f}" y="{ybase+20}" text-anchor="middle" {FONT} font-size="13">{lab}</text>')
    s.append(tail(note))
    (OUT / fname).write_text('\n'.join(s))

single_bars('fig3.svg',
            '图 3  单元级布线后签核 WNS (ns)：四个裕量均为正 (MET)',
            ['CPU Setup', 'CPU Hold', 'GPU Setup', 'GPU Hold'], [1.1083, 0.2684, 2.6283, 0.3881], 3.0, 'ns',
            'DRC 0 / 天线 0；CPU 130,742 µm²、GPU 154,065 µm²（§C.18 / §C.22）')

# 图 2: A2 四处 checklist
s = [head('图 2  A2 四处 1000 题：四处全部 0 失配')]
rows = [('① 优化前 RTL', '1000 / 1000', '✓'),
        ('② 优化后 RTL', '1000 / 1000', '✓'),
        ('③ 优化前整芯片布线后网表', '109,998,624 事件 0 失配', '✓'),
        ('④ 优化后整芯片布线后网表', '100,845,160 事件 0 失配', '✓')]
y = 95
for a, b, c in rows:
    s.append(f'<text x="70" y="{y}" {FONT} font-size="16">{a}</text>')
    s.append(f'<text x="360" y="{y}" {FONT} font-size="16">{b}</text>')
    s.append(f'<text x="640" y="{y}" {FONT} font-size="20" fill="#1a8f3c" font-weight="bold">{c}</text>')
    s.append(f'<line x1="60" y1="{y+12}" x2="700" y2="{y+12}" stroke="#e2e2e2"/>')
    y += 62
s.append(f'<text x="60" y="{y+30}" {FONT} font-size="13" fill="#333">另：GPU 优化后 lane 网表在 1000 题全部 lane 事务（每 lane 17,660 笔）上 0 失配（§C.27）；'
         f'优化前/后整芯片网表为全局布线功能级（非签核）</text>')
s.append(tail('证据：gate/out-full-pnr/gatesim.json、gate/out-opt/gatesim.json、cpu/evidence/run-optimized-v2/'))
(OUT / 'fig2.svg').write_text('\n'.join(s))

# 图 4: NanoChat 三个时间
grouped_bars('fig4.svg',
             '图 4  NanoChat 会话三个时间 (ms)：主指标“整次会话”1.083×',
             ['首个 token', '每个 token', '整次会话'], [29.8, 7.79, 76.5], [26.8, 7.32, 70.7], 90.0, 'ms',
             '主指标 = 整次会话（改的是 P3）；CPU 1.083×；GPU 会话 1.0618×；三个数都来自 token 行 elapsed_cycles', fmt='{:.2f}')

print('figures written:', sorted(p.name for p in OUT.iterdir()))
