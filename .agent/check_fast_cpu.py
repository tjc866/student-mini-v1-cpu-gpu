import re, math, pathlib
base=pathlib.Path(r"sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/console.log")
cand=pathlib.Path(r"cpu/evidence/run-optimized-v2/console.log")
pat=re.compile(r"STUDENT_CPU ordinal=(\d+).*?cycles=0:(\d+)")
def load(p):
    d={}
    for line in p.read_text(errors='ignore').splitlines():
        m=pat.search(line)
        if m: d[int(m.group(1))]=int(m.group(2))
    return d
b=load(base); c=load(cand)
print(len(b),len(c))
ratios=[b[i]/c[i] for i in sorted(b)]
print('geo',math.exp(sum(math.log(r) for r in ratios)/len(ratios)))
print('faster',sum(r>1 for r in ratios),'slower>5',sum(c[i]>1.05*b[i] for i in b))
slow=[(c[i]/b[i]-1,i,b[i],c[i]) for i in sorted(b) if c[i]>b[i]]
slow.sort(reverse=True)
print('max slowdown %.2f%%'%(slow[0][0]*100), slow[0][1:])
org=0
