"""Primary connecting maps for sphere and mod-2 Moore sources.

The file required for the rapid replay records the small connecting maps, not a
claim about the existence of any geometric solution of the secondary equations.
"""
from collections import Counter, defaultdict
from functools import cache
import gzip, json
from binary import *
from moore import combination, evaluate, left_compose
from inputs import CERT, ROOT, BASE
from family import constrained, Affine
from high_source import OUT

OPS = CERT / 'connecting.json.gz'
# kind: domain, codomain, change in absolute stem, change in filtration.
TYPES = {'k':('M','U',0,0), 'j':('U','M',-1,0),
         'extension':('U','M',1,1), 'coextension':('M','U',2,1)}
for kind in ('U','M'):
    for hopf in (1,2,4,8):
        TYPES[kind+str(hopf)] = (kind,kind,hopf-1,1)


def build_maps(data):
    maps = {}
    for file in [ROOT/'work/prime2/w27.res',ROOT/'work/prime2/wid35.res',BASE/'primary/extended.res']:
        with file.open() as f:
            lo, hi, l, r, nb = map(int, f.readline().split())
            gen = []
            cur = defaultdict(Counter)
            for line in f:
                n,s,i,num,*pairs = map(int, line.split())
                gen.append((n,s,i))
                if n < 192:
                    continue
                for idx, val in zip(pairs[::2],pairs[1::2]):
                    m,t,j = gen[idx]
                    e = n+1-m
                    if m>=192 and e in [1,2,3,4,5,8,9]:
                        assert s==t+1
                        # The Milnor masks are ordered by increasing packed exponents.
                        # Bit 0 pairs with xi_1^e. Bit 1 at e=3 pairs with xi_2.
                        cur[m,t,e][j] ^= (val&1)<<i
                        if e==3:
                            cur[m,t,-3][j] ^= ((val>>1)&1)<<i
        assert len(gen)==nb
        for n in range(192,r+1):
            for s in range(lo,hi):
                for e in [1,2,3,-3,4,5,8,9]:
                    if n+abs(e)-1>r:
                        continue
                    key = n,s,e
                    cols = [cur[key][j] for j in range(data.dim[n,s])]
                    if e==1:
                        assert cols == data.h[n,s]
                    assert maps.setdefault(key,cols)==cols
    OPS.write_bytes(gzip.compress(json.dumps([[*key,col] for key,col in maps.items()]).encode(),mtime=0))


def action_range(kind, end, left=193, right=204, low=12, high=45):
    a,b,i,j = TYPES[kind]
    for n in range(max(left,left-i), min(right-(a=='M'),right-i-(b=='M'))+1):
        for s in range(low, high-j+1):
            yield n,s


class Actions:
    def __init__(self, m):
        self.m = m
        self.mats = {(n,s,e):v for n,s,e,v in json.loads(gzip.decompress(OPS.read_bytes()))}

    @cache
    def get(self, key, n, s):
        m=self.m
        src,dst,i,j=TYPES[key]
        if key=='k':return m.k(n,s)
        if key=='j':return m.j(n,s)
        if key[0]=='U':return self.mats[n,s,int(key[1:])]
        t=n+i,s+j
        if key=='coextension':
            return (compose(self.mats[n,s,-3],m.bottom(n,s))+
                    compose(self.mats[n+1,s,2],m.top(n,s).reps))
        bottom=Solver(m.bottom(*t))
        top=m.top(*t)
        def attach(bot,up):
            return bottom.coordinates(bot) | (top.project(up)<<len(bottom))
        if key=='extension':
            return [attach(h,e^f) for h,e,f in zip(self.mats[n,s,2],self.mats[n,s,3],
                                                 self.mats[n,s,-3],strict=True)]
        assert key[0]=='M'
        deg=int(key[1:])
        bot,up,cross=self.mats[n,s,deg],self.mats[n+1,s,deg],self.mats[n,s,deg+1]
        return ([attach(apply(bot,x), apply(cross,x)) for x in m.bottom(n,s)]
                +[attach(0,apply(up,y)) for y in m.top(n,s).reps])

    def dimension(self,K,n,s):
        return self.m.data.dim[n,s] if K=='U' else len(self.m.k(n,s))

    def d(self,K,n,s):
        return self.m.data.m[n,s,0] if K=='U' else self.m.differential(n,s)

    def d2_commutator(self,key,n,s):
        u,v,i,j=TYPES[key]
        a=self.get(key,n,s)
        b=self.get(key,n-1,s+2)
        c=self.d(u,n,s)
        d=self.d(v,n+i,s+j)
        assert len(c)==len(a)
        size=self.dimension(v,n+i-1,s+j+2)
        bt=rows(b,size)
        for off,(ax,dx) in enumerate(zip(a,c,strict=True)):
            y=left_compose(bt,dx)
            z=combination(d,ax,size)
            for k,(v,w) in enumerate(zip(y,z,strict=True)):
                yield v^w,(key,n,s,off,k)

    def check(self,low=12,high=45):
        system=Affine()
        checks=Counter()
        new=[]
        for key in TYPES:
            for n,s in action_range(key,2,left=194,right=204,low=low,high=high):
                for x,tag in self.d2_commutator(key,n,s):
                    checks[key]+=1
                    if x:
                        if x & 1 and len(new)<20:print('differs at chosen point',tag,hex(x)[:32])
                        try:
                            if system.add(x):new.append([tag,hex(x)])
                        except ValueError:
                            print('inconsistent',tag,x)
                            raise
        info=dict(checks=checks,equations=new)
        print('actions',checks,'new',len(new))
        return system,info

    def induced(self,p,key,n,s):
        u,v,i,j=TYPES[key]
        a=(p.u if u=='U' else p.space)(n,s)
        b=(p.u if v=='U' else p.space)(n+i,s+j)
        return induce(a,b,self.get(key,n,s))


if __name__=='__main__':
    m,q=constrained(OUT)
    build_maps(m.data)
    a=Actions(m)
    sys,info=a.check()
    (CERT/'commutation.json').write_text(json.dumps(info,indent=1)+'\n')
