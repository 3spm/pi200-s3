from common import *
from inputs import BASE
from page4_uniform import compressed
from fifth import Sequence
from family import Affine
from functools import cache
from collections import Counter
def model(p='next',left=194):
    m,_=constrained(CERT/'region.json.gz')
    t=build(m,left=left)
    if p:t.specialize(int(json.loads((BASE/f'swarm/n27/{p}.json').read_text())['assignment'],16))
    return t
def test(t):
    red=t.reduced()
    for n,s in [(198,26),(197,29),(197,30),(199,23),(198,27),(200,27),(199,31)]:
        for K in ['M','U']:
            k=K,n,s
            a,b=t.spaces(*k); u,v=t.spaces(K,n-1,s+3)
            print(k,'B',a.boundaries,b.boundaries,'Z',a.reps,b.reps,'Y',u.boundaries,v.boundaries,v.reps)
            print('d3',[(x,[(w,list(bits(y)))for w,y in zip(v.reps,col)if y])for x,col in zip(a.reps,red[k])])
            for key in (['k','coextension','M2','M4'] if K=='M' else ['j','extension','U1','U2']):
                if n>199 and key in ['M4']:continue
                print(key,t.actions.get(key,n,s),end=' ')
            print()
if __name__=='__main__':
    import sys
    test(model(None if 'free'in sys.argv else 'next'))
