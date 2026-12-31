"""The stable nu comparison in the long signed diagram."""
from fz20 import here,ordinary,run
import estables as e

def columns(stems,grades,moore=False):
    (lo,hi),(a,b)=stems,grades
    assert not moore and (lo,hi,a,b)==(186,207,17,31)
    U=ordinary(lo,hi,a,b)
    S=e.load()
    # Counts in Lin's stem-graded data at grade 16.
    assert sum(len(S.rows[n,16])for n in range(199))==419
    for n,c in enumerate([5,7,6,4,4],199):
        for j in range(c):
            g=n,16,j
            assert len(S.rows[n,16])==j and g not in S.d
            S.rows[n,16].append(g)
            S.d[g]={}
    T=[(n+4,s+3,i,[(n+1-m,j,z)for (m,t,j),z in d.items()
                  if m+4>=lo and s>16 and n+1-m<=21])
       for (n,s,i),d in S.d.items()if lo<=n+4<=hi and 16<=s<=b-3]
    assert len(U)==1470 and len(T)==1253
    return U,T

if __name__=='__main__':
    run(here/'fz21.hpp',columns,(186,207),(17,31),(16,15,13,11,9,7,6,5,4,3,2))
