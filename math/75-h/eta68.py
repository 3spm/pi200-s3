"""Exclude the top label 2 at 12 in the Moore image of Y12[2]."""
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError('Use assertions')
here=Path(__file__).resolve().parent
math=here.parent
import mixed_low

def main():
    data=mixed_low.v23.data
    def rows(name):
        for line in (data/name).read_text().splitlines():
            yield tuple(map(int,line.split()))
    lin={(n,s,k):1<<i for n,s,i,t,k in rows('lin38.ids')}
    labels={(n,s,1<<i):(t,lin[n-t,s,k]) for n,s,i,t,k in rows('q198.ids') if n==195 and s<=12}
    assert [labels[195,12,b] for b in (8,16,32)]==[(1,1),(1,2),(1,4)]
    assert labels[195,11,4]==(0,4)
    B=mixed_low.v23.upper.comparison.read(data/'cmp44w14.txt')
    assert [i for i in range(4) if B[199,12,i,1]]==[2]
    assert all(not B[199,13,i,j] for i in range(6) for j in range(5))
    inc=here/'eta68.hpp'
    mixed_low.run(inc)

if __name__=='__main__':main()
