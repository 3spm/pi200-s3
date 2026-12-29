"""The eta and Moore comparisons for the three ordinary symbols at 14."""
from pathlib import Path
import mixed_low
import v23

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here=Path(__file__).resolve().parent


def primary():
    space={0}
    for v in [8,32,68,115,124]:
        space|={x^v for x in space}
    assert space=={x for x in range(128) if all((x&u).bit_count()%2==0 for u in (69,70))}
    _,ids,cols=v23.rows(v23.data/'q198.res')
    def group(n,s):
        return [u for u in ids if u[:2]==(n,s)]
    def sq(n,s,d):
        return [sum(1<<j for m,t,j in group(n+d-1,s+1)
                    if cols[m,t,j].get(i,0)&1)
                for i,u in enumerate(ids) if u[:2]==(n,s)]
    assert sq(181,14,1)==[0,0,16,0,0]
    assert sq(181,14,16)==[2,0,6,18,0]
    assert sq(182,13,8)==[16,0,0,0]
    assert sq(189,14,8)==[0]*7
    B=v23.upper.comparison.read(v23.data/'cmp44w14.txt')
    assert sum(1<<j for _,_,j in group(195,11) if B[199,12,j,1])==4
    print('PASS primary columns on the Moore spectrum and B(Y12[2])',flush=True)


if __name__=='__main__':
    primary()
    mixed_low.run(here/'a29x14.hpp',(174,193),(9,20),(13,12,10,8,6),moore=True)
