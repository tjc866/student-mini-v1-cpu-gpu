import io
p = 'HANDOFF.md'
s = io.open(p, encoding='utf-8').read()
old = 'Restart=always'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, 'Restart=on-failure')
s += '\n- 09:56 把 unit 的 Restart 改成 on-failure 并重启了一次（避免跑完后 gatesim.json 存在时无限重启打 DONE）；gatesim2 新 pid 772\n'
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
