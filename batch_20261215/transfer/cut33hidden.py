"""XOR certificates in the signed mixed system for the (201,28) input."""
from pathlib import Path
import sys
regen='--generate' in sys.argv
hm=Path(__file__).resolve().parent
B=hm.parents[1]/'bockstein_20261214'
sys.path.insert(0,str(B))
sys.argv=['left_hidden.py','rawloop','-1','0','6','194','203','12','39']
exec((B/'left_hidden.py').read_text().replace("BASE/'left'/(tag+'.txt.c.gz')","hm/'swR.txt.c.gz'").replace("assert data['free']<20000","assert data['free']<200000").replace("frozenset(x)","frozenset(f+150000 if f else 0 for f in x)").split('def run():')[0])
src=(201,28,1)
assert not any(c(q,src)for q in Q[201,28])
def claim(j):
    dst=(201,29,j)
    assert not any(c(dst,p) for p in P[201,29])
    return {h(dst,src)}^({0} if j==4 else set())
def build():
    piv={}
    for n in range(high,low-1,-1):
        for s in range(smin,smax+1):
            for q in Q[n,s]:
                for g in range(wid+1):
                    for z in P[n+1-g,s-2]:
                        for i,row in enumerate(mixed(q,z)):
                            if not row:continue
                            x=set(row);p={(q,z,i)}
                            while x:
                                k=max(x)
                                assert k
                                if k not in piv:
                                    piv[k]=x,p
                                    break
                                a,b=piv[k];x^=a;p^=b
    def cert(j):
        x=claim(j);p=set()
        while x:
            a,b=piv[max(x)];x^=a;p^=b
        return sorted(p)
    return {str(j):cert(j)for j in [1,2,4]}
path=hm/'cut33hidden.json'
if regen:path.write_text(json.dumps(build())+'\n')
r=json.loads(path.read_text())
for j in [1,2,4]:
    x=claim(j)
    for q,z,i in r[str(j)]:
        q,z=tuple(q),tuple(z)
        assert q in Q[q[:2]] and z in P[z[:2]]
        assert low<=q[0]<=high and smin<=q[1]<=smax and q[1]-2==z[1] and 0<=q[0]+1-z[0]<=wid
        x^=mixed(q,z)[i]
    assert not x
    print('PASS bit',1<<j,'value',int(j==4),'from',len(r[str(j)]),'equations')
