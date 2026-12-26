"""Six- and five-cell comparisons in the upper strip. Supply bounds_20261220."""
import os,sys
from pathlib import Path
a=Path(sys.argv[1]) if len(sys.argv)>1 else Path(os.environ['A'])/'bounds_20261220'
a=a.resolve()
sys.argv=[sys.argv[0],str(a/'source')]
sys.path[:0]=[str(a/'proofs'),str(a/'source/work/secondary'),str(Path(__file__).resolve().parents[1] / '14-prime2-mixed-tests')]
from chartcalc import P, D, B, d2, app, hidden, raw, span
from coaction import coaction
if not __debug__:raise ValueError('Use assertions')
Q=P.Q
def y(n,s,x,d,h=1):
 return app(Q(n,s,d,h),x)
K=coaction({0,1,8,9,12,13},{(0,1),(8,9),(12,13),(0,8),(1,9),(8,12),(9,13)})
print(K)
def delta(n,s,w):
 z={}
 for i in [8,9,12,13]:
    for j,x in enumerate(w):
        if x and (j,i) in K:z[i]=z.get(i,0)^y(n+j,s,x,i-j,K[j,i])
 return {u:k for u,k in z.items() if k}
assert P.dim[190,28]==4 and P.dim[189,31]==6
assert not d2(190,28,17,1)
assert D(190,28,17,1)=={7036:9,7037:2,1085:128}
assert span(B(190,28,1))=={0,16,32,48}
assert not delta(189,28,(1,1))
for b in [2,9,16,32,128]:
 r=delta(188,31,(b>>6,b&63));print('δ',b,r)
 assert r==({13:4} if b==9 else {})
for d in [8,9,12]:
 assert not any(Q(188+d,31,13-d,K[d,13]))
assert not hidden(189,28,8,1)
assert not any(Q(189,29,8))
assert not any(Q(197,30,4)) and not any(Q(200,30,1))
def topcols(n,s,k):
 return [hidden(n,s,k,t).get(0,0)%2**P.dim[n+k-1,s+2]for t in raw(n,s)]
assert topcols(197,30,4)==[8,8,64,0,64]
for t in raw(201,30,1):
 r=d2(201,30,t,1)
 assert all((z&5) in (0,5)for z in r.values())
 print('M(201,30)',t,r)
print('M(190,28) coefficient p7036 vanishes.')
K=coaction({0,4,6,8,10},{(0,4),(0,8),(4,6),(6,10),(8,10)})
print(K)
assert P.dim[195,29]==4 and P.dim[194,32]==7
assert not d2(195,29,256,4)
assert D(195,29,256,4)=={7036:5,7037:2}
assert span(B(195,29,4))==span([8,292,64,32])
for d in (4,6,8,10):assert y(191,29,16,d,K[0,d])==int(d==10)
for u in [5,2,8,292,64,32]:
 q=y(190,32,u>>7,10,K[0,10])^y(194,32,u&127,6,K[4,10]);print('λ',u,q)
 assert q&3==({5:1,2:2}.get(u,0))
for n,k,cs in [(196,4,[36,8,0,8,0,32]),(198,2,[0,8,48,0,32,32])]:
 assert all(not any(Q(n,h,k))for h in (31,32))
 assert topcols(n,31,k)==cs
 assert all(not (v&3)for t in raw(n,31)for v in hidden(n,31,k,t).values())
print('The ordinary third differential from U(200,30)[1] has bit 1 equal to p7036.')
from chartcalc import u,t
row=u.chart['200,30']
assert row['source_cycles']==[1,2,4,16,32,64] and row['source_cycles_exact']
assert row['target_B2_is_exact'] and row['target_B2_upper']==[8]
assert row['quotient_tests']==[1,2,4,16,32]
r={(x,h):list(u.bits(v)) for x in row['source_cycles']for h in row['quotient_tests'] if (v:=t.tx.reduce(u.chart_value(row,x,h)))}
assert r=={(1,1):[2378],(1,2):[2282,2378],(1,4):[2378],(2,2):[0]},r
print('Thus p2378 vanishes, p2282 equals p7037 and the third rank is exactly one.')
