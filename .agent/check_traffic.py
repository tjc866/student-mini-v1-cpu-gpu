import re,pathlib
base=pathlib.Path(r"sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/console.log")
for name,cand in [('F',pathlib.Path(r"cpu/evidence/run-optimized-v2/console.log")),('S',pathlib.Path(r"sources/build/student-mini/cpu/f6e2969b5cc7a7fe2215be80c3ee6641dbad63a83e07df4543af81dbeff9ea84/console.log"))]:
 def load(p):
  ib=db=0
  for line in p.read_text(errors='ignore').splitlines():
   if line.startswith('STUDENT_CPU ordinal='):
    m=re.search(r'ibus_bytes=0:(\d+) dbus_bytes=0:(\d+)',line)
    if m: ib+=int(m.group(1)); db+=int(m.group(2))
  return ib,db
 b=load(base); c=load(cand)
 print(name,b,c,'ibus %+.1f%%'%((c[0]/b[0]-1)*100),'dbus %+.1f%%'%((c[1]/b[1]-1)*100))
