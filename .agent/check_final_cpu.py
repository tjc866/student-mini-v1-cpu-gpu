import re, math, pathlib
base=pathlib.Path(r"sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/console.log")
cand=pathlib.Path(r"sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/console.log")
pat=re.compile(r"STUDENT_CPU ordinal=(\d+).*?cycles=0:(\d+)")
def load(p):
    d={}
    for line in p.read_text(errors='ignore').splitlines():
        m=pat.search(line)
        if m: d[int(m.group(1))]=int(m.group(2))
    return d
b=load(base); c=load(cand)
slow=[(c[i]/b[i]-1,i,b[i],c[i]) for i in sorted(b) if c[i]>1.05*b[i]]
slow.sort(reverse=True)
print('slow>5%',len(slow))
for r,i,x,y in slow[:8]: print('ord',i,'%+.1f%%'%(r*100),x,y)
print('max +%.1f%%'%(slow[0][0]*100))
print('geomean',math.exp(sum(math.log(b[i]/c[i]) for i in b)/len(b)))
