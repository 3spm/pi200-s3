"""Stable comparison for the earlier connecting changes in degree 200."""
from pathlib import Path
import subprocess
from fz20 import m, ordinary, run, here, base
from eta25 import lower

def compare(tmp):
    src,alg,out=(tmp/name for name in ('res','alg','comparison'))
    v=m.v23
    d=v.upper.resolution(src)
    v.table(alg,12)
    cc=v.j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=28')
    subprocess.run([v.build(cc,tmp),alg,src,v.data/'lin38.res',out,'0'],check=True)
    c=v.upper.comparison.read(out)
    assert d[201,19]==5 and d[201,20]==6 and d[200,27]==7
    for i in range(7):
        for j in range(6):
            if j!=4:
                assert c[200,27,j,i]==0
    print("PASS primary stabilization at X27 misses all but bit 16",flush=True)
    return c

def cols(stems,grades,moore=False):
    (lo,hi),(a,b)=stems,grades
    assert not moore and a==18 and hi<=205
    S=lower()
    return ordinary(lo,hi,a,b),[(n+2,s+2,i,[(n+1-m,j,z)for (m,t,j),z in d.items()
                  if m+2>=lo and s>16 and n+1-m<=21])
       for (n,s,i),d in S.d.items()if lo<=n+2<=hi and 16<=s<=b-2]

if __name__=='__main__':
    m.compare=compare
    run(here/'sigma27.hpp',cols,(187,203),(18,25),(14,13,11,9,7,5))
