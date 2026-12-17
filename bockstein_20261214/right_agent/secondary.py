"""Common right operations on actual two-cell coefficient sources."""
from pathlib import Path
from functools import cache
from collections import defaultdict,Counter
from zipfile import ZipFile
import sys,gzip,json,pickle,time,resource
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from inputs import BASE,ROOT,SNAPSHOT,HOME_ZIP
from binary import *
from moore import symbols,combination,left_compose,evaluate
from family import Affine
start=time.monotonic()
def log(*a):print(round(time.monotonic()-start,2),round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/2**20,1),*a,flush=True)
tags=0,1,2,4,8
sources={2:('delta/ceta18/u_ceta','18'),4:('crossed_nu/high18/u_cnu','18'),8:('delta/csigma20/u_csigma','20')}
prefix='numerical_upper_workspace/'
sys.path.insert(0,str(ROOT/'work/continuation/three_cell'))
import probe
class Primary:
    def __init__(self,z):
        file=HERE/'merged.res'
        data=z.read(prefix+'delta/ceta18/u_merged.res')
        if not file.exists() or file.read_bytes()!=data:file.write_bytes(data)
        self.U=probe.Primary(file)
        self.dim=self.U.D
        self.cells=C=defaultdict(list)
        for k,(path,_) in sources.items():
            with z.open(prefix+path+'.ids')as f:
                for line in f:
                    n,s,j,c,i=map(int,line.split())
                    assert j==len(C[k,n,s])
                    C[k,n,s].append((c,i-self.U.bs(n-c*k,s)))
    @cache
    def Q(self,n,s,d,u=1):
        assert 1<=d<=24 and 160<=n and n+d-1<=204 and 10<=s<35,(n,s,d,u)
        return [sum(dot(self.U.A.get((n,s,d,i,j),0),u)<<j for j in range(self.dim[n+d-1,s+1])) for i in range(self.dim[n,s])]
    @cache
    def raw(self,k,n,s):
        assert 160+k<=n<=204 and 11<=s<=34,(k,n,s)
        d=self.dim[n,s]
        if not k:return units(d),Solver(units(d))
        e=self.Q(n-k,s,k)
        bd=self.Q(n-k+1,s-1,k)
        if k==1:
            y=complement(bd,units(d))+[x<<d for x in kernel(e)]
        else:
            C=self.cells[k,n,s]
            r=[i for i in range(len(e)) if (1,i)not in C]
            V=Solver([e[i]for i in r])
            y=[1<<i if not c else ((1<<i)^apply([1<<j for j in r],V.coordinates(e[i])))<<d for c,i in C]
        S=Solver(y+bd)
        assert len(y)==d+len(e)-rank(e)-rank(bd) and len(S)==len(y)+rank(bd)
        assert not any(apply(e,x>>d)for x in y)
        return y,S
    def dim2(self,k,n,s):return len(self.raw(k,n,s)[0])
    def project(self,k,n,s,x):
        y,S=self.raw(k,n,s)
        return S.coordinates(x)&((1<<len(y))-1)
    def map(self,key,n,s):
        a,b,w,f,terms=key
        y,S=self.raw(a,n,s)
        z,T=self.raw(b,n+w,s+f)
        m=self.dim[n,s];p=self.dim[n+w,s+f]
        ans=[0]*len(y)
        for src,dst,mask in terms:
            j=n-src*a
            d=w+f+src*a-dst*b
            if not f:assert d==0
            A=self.Q(j,s,d,mask) if f else units(self.dim[j,s])
            for i,x in enumerate(y):
                ans[i]^=apply(A,(x>>m if src else x&((1<<m)-1)))<<(p if dst else 0)
        return [T.coordinates(v)&((1<<len(z))-1)for v in ans]

def ops():
    for k in tags:
        if k:
            yield f'j{k}', (0,k,0,0,((0,0,1),))
            yield f'p{k}', (k,0,-k,0,((1,0,1),))
        for d in tags[1:]:
            yield f'h{d}C{k}',(k,k,d-1,1,((0,0,1),(1,1,1),(1,0,1)) if k else ((0,0,1),))
            if k and max(k,d)<=4 and d in (2*k,k//2):
                u=1<<min(k,d)
                yield f'ex{d}C{k}',(0,k,d+k-1,1,((0,1,1),(0,0,u^int(k<d))))
                yield f'co{d}C{k}',(k,0,d-1,1,((0,0,1),(1,0,u^int(k>d))))

def index(k,n,s,i,j):
    assert 0<=i<64 and 0<=j<64
    return (k<<26)|(n<<18)|(s<<12)|(i<<6)|j

class System:
    def __init__(self):
        self.piv={};self.count=0
    def add(self,eq):
        self.count+=1
        eq=set(eq)
        while eq:
            p=max(eq)
            if not p:raise ValueError('contradiction')
            eq.remove(p)
            if p not in self.piv:
                self.piv[p]=tuple(eq)
                return True
            eq.symmetric_difference_update(self.piv[p])
        return False
    def normal(self,eq):
        eq=set(eq);out=set()
        while eq:
            p=max(eq);eq.remove(p)
            if p in self.piv:eq.symmetric_difference_update(self.piv[p])
            else:out.add(p)
        return out
    def read(self,k,stream):
        for line in stream:
            x=line.strip().rstrip(b',')
            if x in [b'[',b']',b'']:continue
            a=set()
            for t in json.loads(x):
                if t is None:v=0
                else:
                    (m,f,j),(n,s,i)=t
                    e=m+1-n
                    assert f==s+2 and 0<=e<=2 and (not e or k==0)
                    v=index((10+e if e else k),n,s,i,j)
                a.symmetric_difference_update((v,))
            self.add(a)
    def commute(self,P,key,n,s):
        a,b,w,f,terms=key
        A=P.map(key,n,s)
        t=P.dim2(b,n+w-1,s+f+2)
        B=rows(P.map(key,n-1,s+2),t)
        for i,x in enumerate(A):
            for j,y in enumerate(B):
                eq={index(a,n,s,i,p) for p in bits(y)}
                eq.symmetric_difference_update(index(b,n+w,s+f,p,j) for p in bits(x))
                self.add(eq)
    def moore(self,P,n,s):
        y,_=P.raw(1,n,s)
        z,_=P.raw(1,n-1,s+2)
        d=P.dim[n,s]
        inc=[P.project(1,n-1,s+2,1<<j) for j in range(P.dim[n-1,s+2])]
        for i,x in enumerate(y):
            if x>>d:
                for j,b in enumerate(rows(inc,len(z))):
                    if z[j]>>P.dim[n-1,s+2]:continue
                    eq={index(11,n-1,s,u,v)for u in bits(x>>d) for v in bits(b)}
                    eq.add(index(1,n,s,i,j))
                    self.add(eq)
    def collapse(self):
        for key in sorted(self.piv):
            e=set()
            for v in self.piv[key]:e.symmetric_difference_update(self.piv.get(v,(v,)))
            self.piv[key]=tuple(e)
    def export(self,P):
        ids={0:0}; mats={}
        for k in tags:
            for n in range(161+k,205):
                for s in range(11,33):
                    d=P.dim2(k,n,s);h=P.dim2(k,n-1,s+2)
                    mat=[]
                    for i in range(d):
                        row=[]
                        for j in range(h):
                            e=self.normal((index(k,n,s,i,j),))
                            row.append(sum(1<<ids.setdefault(v,len(ids))for v in e))
                        mat.append(row)
                    mats[k,n,s]=mat
        log('parameters',len(ids)-1,'total matrices',len(mats),'largest support',max(symbols(m).bit_count()for m in mats.values()))
        return mats,list(ids)

def mixedops():
    yield from ops()
    yield 'M_to_Cnu',(1,4,5,1,((0,0,4),(0,1,1),(1,0,8),(1,1,2)))
    yield 'Cnu_to_M',(4,1,2,1,((0,0,3),(0,1,1),(1,0,15),(1,1,5)))

def load():
    with ZipFile(HOME_ZIP) as z:
        P=Primary(z)
        S=System()
        raw=json.loads((ROOT/SNAPSHOT/'beta_homology_raw.json').read_text())
        for path in raw['input_sha256']:
            if path.endswith('json'):
                with (ROOT/'work'/path).open('rb') as f:S.read(0,f)
        S.collapse()
        log('ordinary',len(S.piv),S.count)
        assert len(S.piv)==68047
        for k,(p,w)in sources.items():
            with z.open(prefix+p+w+'.json')as f:S.read(k,f)
            log('cone',k,len(S.piv),S.count)
        S.collapse()
        for n in range(162,205):
            for s in range(11,33):
                S.moore(P,n,s)
        for name,key in mixedops():
            a,b,w,f,terms=key
            init=len(S.piv)
            for n in range(161+a,205):
                for s in range(11,33-f):
                    if not 161+b<=n+w<=204:continue
                    try:S.commute(P,key,n,s)
                    except Exception:print(name,n,s);raise
            log(name,'new',len(S.piv)-init)
        log('joined',len(S.piv),S.count)
        S.collapse()
        mats,ids=S.export(P)
    with gzip.open(HERE/'coefs.pkl.gz','wb') as f:pickle.dump((mats,ids),f)
    log('saved')
if __name__=='__main__':load()
