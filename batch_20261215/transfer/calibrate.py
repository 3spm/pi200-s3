"""Descriptive comparison only. These rates are not bounds on b_200."""
import sys,json
from pathlib import Path
from collections import defaultdict
here=Path(__file__).resolve().parent
old=here.parents[1]/'bockstein_20261214'
# 2-primary multiplicities of S^3 in degrees 4..36, with b_n either 0 or 1.
# Table links in bshort.md. All higher-stem extrapolations are heuristic.
aa=[1,1,0,1,1,0,0,1,2,1,2,2,1,1,1,2,2,2,1,2,1,1,0,3,3,3,3,4,3,1,4,2,3]
b4={6,13,14,20,21,22,26,28,29,30,33,35}
length={n:c+2*(n in b4)for n,c in enumerate(aa,4)}
assert sum(length.values())==79 and len(b4)==12
E=defaultdict(list)
H=defaultdict(list)
with (old/'left/full21.res').open()as f:
    assert list(map(int,next(f).split()))[:4]==[0,46,3,204]
    raw=[]
    for w in f:
        n,s,j,k,*pairs=map(int,w.split())
        if n in length:
            assert j==0 and s not in E[n]
            E[n].append(s)
            for i,v in zip(pairs[::2],pairs[1::2]):
                m,t,ii=raw[i]
                if n==m:
                    assert t+1==s and v==1
                    H[n].append(t)
        raw.append((n,s,j))
assert all(len(E[n])>=x for n,x in length.items())
sure=[n for n in sorted(b4) if len(E[n])==length[n] and len(H[n])==1]
hidden=[n for n in sorted(b4) if not H[n]]
assert sure==[6,13,14,20,21] and hidden==[26,33]
def compare(lo):
    A=sum(x for n,x in length.items() if n>=lo)
    b=sum(n>=lo for n in b4)
    vmin=sum(n>=lo for n in sure)
    vmax=b-sum(n>=lo for n in hidden)
    def scale(v):return round(64*(b-v)/(A-2*v),3)
    return dict(degrees=[lo,36],total_length=A,b4=b,unadjusted=scale(0),
        primary_count_range=[vmin,vmax],scaled_after_removing_primary_pairs=[scale(vmax),scale(vmin)])
data=dict(scope='Reference rates only. No probability model, no change to the certified bounds.',
    rows=[dict(n=n,length=x,b=int(n in b4),e2=E[n],primary=H[n])for n,x in length.items()],
    visible_by_dimension=sure,hidden_by_zero_primary=hidden,windows=[compare(lo)for lo in (4,20,22,26,28)])
f=here/'calibrate.json'
txt=json.dumps(data,indent=2)+'\n'
if '--write'in sys.argv:f.write_text(txt)
assert f.read_text()==txt
for w in data['windows']:print(w)
