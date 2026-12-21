"""Independent finite checks for (13)-(15). Run with Python 3.11+ and assertions."""
from pathlib import Path
from itertools import combinations_with_replacement,product
import csv
from image_bounds import compatible, invariants

if not __debug__:
    raise RuntimeError('Assertions required')
BASE=Path(__file__).resolve().parents[1]

def l2(S):
    n=len(S)
    assert n>=1 and n & (n-1)==0
    return n.bit_length()-1

def test_groups(exp):
    m=tuple(2**n for n in exp)
    Q=set(product(*(range(n) for n in m)))
    zero=(0,)*len(exp)
    def add(x,y):
        return tuple((i+j)%n for i,j,n in zip(x,y,m))
    def twice(x):
        return add(x,x)
    Q2={x for x in Q if twice(x)==zero}
    Q4={x for x in Q if twice(x) in Q2}
    assert {twice(x) for x in Q4}==({twice(x) for x in Q} & Q2)
    q1,q2,z=invariants(exp)
    assert q1==l2(Q2) and q2==l2({twice(x) for x in Q4}) and z==l2({twice(twice(x)) for x in Q})
    seen={frozenset((zero,))}
    todo=list(seen)
    while todo:
        B=todo.pop()
        cost=l2(Q)-l2(B)
        b=l2({twice(x) for x in B})
        a=1+l2(B)-2*b
        d0=l2(Q2)-l2(Q2 & B)
        d1=l2(Q4)-l2({add(x,y) for x in B for y in Q2})
        assert cost==d0+d1+z and a+b==1+q1-d0 and b==q2-d1
        assert max(0,q2+z-cost)<=b<=q2 and 1+l2(Q)-cost<=a+2*b<=1+q1+q2
        assert compatible((a,b,a+b,a+2*b),exp,cost,cost)
        for x in Q4-B:
            if twice(x) not in B:
                continue
            new=B|frozenset(add(y,x) for y in B)
            if new not in seen:
                seen.add(new)
                todo.append(new)
    return len(seen)

def test_intervals():
    # V_i in stem m-1 has one interval, supported on indices s+1 through end.
    # The entry map A'_i -> A'_0 is zero. Compute the image in V_j by
    # composing the actual transition matrices (here one-by-one).
    count=0
    for s in range(8):
        for end in range(s+1,14):
            def live(i):return s<i<=end
            for j in range(1,11):
                for n in range(j+1,16):
                    x=int(live(n))
                    for i in reversed(range(j,n)):
                        x*=int(live(i+1) and live(i))
                    cost=int(s<j and end>=n)
                    assert x==cost
                    assert cost-int(s<j and end>=n+1)==int(s<j and end==n)
                    count+=1
    return count

if __name__=='__main__':
    examples=0
    for rank in range(1,4):
        for exp in combinations_with_replacement(range(1,6),rank):
            if sum(exp)<=6:
                examples+=test_groups(exp)
    print('Verified actual Q and B subgroup pairs, with 4B=0:',examples)
    print('Verified individual intervals and target-column losses:',test_intervals())
    rows=[tuple(map(int,r)) for r in list(csv.reader((BASE.parent/'outputs/Pi200-allowed.csv').open()))[1:]]
    assert len(rows)==787
    for row in rows:
        a,b,g,L,*_=row
        exp=[1]*(a-1)+[2]*b
        assert compatible(row,exp,0,0)
        q1,q2,z=invariants(exp)
        assert (q1-q2+1,q2,z)==(a,b,0)
        # At zero loss these two equalities determine a unique integer pair.
        assert sum(exp)==L-1 and q1==g-1
    print('Zero-loss recovery passed for all',len(rows),'synthetic quotient presentations.')
    print('No presentation of the actual projected group is inferred.')
