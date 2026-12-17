from blocks import *
with contextlib.redirect_stdout(io.StringIO()):
 vals=V(t)
def show(k,n,s):
 key=k,n,s; dst=k,n-1,s+3
 (sr,hi),(bl,bh)=t.spaces(*key)
 raw=P.raw(*key)[0]
 print(key,'D',P.dim[n,s],P.dim[n-k,s],'B',compose(raw,bl),compose(raw,bh),'extra',compose(raw,hi) if rank(sr)<rank(hi) else [],'destB2',compose(P.raw(*dst)[0],t.target(*dst).boundaries))
 for x,col in zip(compose(raw,sr),columns(t,vals,key)):
    print(x,{b:apply(P.raw(*dst)[0],v)for b,v in col.items()})
for k,n,s in [(1,194,25),(1,193,28),(1,193,29),(1,201,26),(1,202,23)]:
 show(k,n,s)
 print("Z2 B2",[[compose(P.raw(k,n,s)[0],b)for b in z]for z in t.spaces(k,n,s)])
for name,key in sec.mixedops():
 if name=='h8C1':
  print(name,key)
  for n,s in [(194,25),(193,29)]:
   print(n,s,P.raw(1,n,s)[0], compose(P.raw(1,n+7,s+1)[0],P.map(key,n,s)))
