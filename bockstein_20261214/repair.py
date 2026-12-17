from page4 import *
from moore import symbols
t=default()
z=balanced(t)
a=t.reduced()
v,w=a['M',200,21],a['M',199,24]
d=symbols(v)|symbols(w)
print('a',evaluate(v,z),evaluate(w,z), 'bits',list(bits(d))[:40],d.bit_count(),flush=True)
for i in bits(d):
 q=t.system.extend(z^(1<<i))
 E=t.evaluate(q)
 err=t.square(E)[1]
 if len(err)<2:print(i,err)
 if not err:
    print('WIN',i)
    break
