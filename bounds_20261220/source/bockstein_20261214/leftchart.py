"""Universal comparison tests for unstable products on the left."""
from functools import cache
from collections import Counter
from leftops import read
from leftjoin import constant,lock
from common import build
from binary import *
from family import *
from moore import evaluate
from inputs import BASE
from d3flags import chart_value

class Operation:
    def __init__(self,degree,filtration,component=0,width=15):
        self.w,self.f=degree,filtration
        self.name=f'p{degree}_{filtration}_{component}w{width}'
        self.path=BASE/'left'/((self.name if degree!=1 else 'eta21')+'.txt')
        self.a,self.r=read(self.path)
        self.d=degrees()
    def mat(self,n,s):
        v=self.a.get((n,s),{})
        return [[v[j,i] for j in range(self.d[n+self.w,s+self.f])] for i in range(self.d[n,s])]
    def rows(self,r):
        w,f=self.w,self.f
        for key,a in r.items():
            n,s=map(int,key.split(','))
            b=r.get(f'{n+w},{s+f}')
            if not b:continue
            A,B=self.mat(n,s),self.mat(n-1,s+3)
            C,D=evaluate(A,1),evaluate(B,1)
            src0,_=constant(A)
            _,trg0=constant(B)
            src=intersection(a['source_cycles'],src0)
            # Pull back membership of the next source through L.
            impossible=annihilator(b['source_cycles'],self.d[n+w,s+f])
            constraints=[sum(dot(h,y)<<j for j,y in enumerate(compose(C,src)))for h in impossible]
            src=compose(src,annihilator(constraints,len(src)))
            target=intersection(b['quotient_tests'],annihilator(trg0,self.d[n+w-1,s+f+3]))
            bad=annihilator(a['quotient_tests'],a['target_dimension'])
            constraints=[sum(dot(h,y)<<j for j,h in enumerate(target))for y in compose(D,bad)]
            trg=compose(target,annihilator(constraints,len(target)))
            for x in src:
                y=apply(C,x)
                for h in trg:
                    e=sum(dot(h,c)<<j for j,c in enumerate(D))
                    if not y and not e:continue
                    u=chart_value(a,x,e)
                    v=chart_value(b,y,h)
                    assert u is not None and v is not None
                    yield u^v,(self.name,n,s,x,y,h)

@cache
def degrees():
    with (BASE/'left/full21.res').open() as f:
        next(f)
        return Counter(tuple(map(int,line.split()[:2]))for line in f)

def scan():
    t=build()
    old=t.system.extend(t.point)
    factors=[(1,1)]+[tuple(map(int,x.name[1:].split('w')[0].split('_'))) for x in sorted((BASE/'left').glob('p*w15.ok'))]
    result={}
    for factor in factors:
        l=Operation(*factor)
        possible=[i for i in (2,3) if l.d[l.w+2,l.f+i]]
        if possible:
            print(factor,'possible d',possible);continue
        start=len(t.extra)
        k=0
        for row,tag in l.rows(t.chart):
            k+=1
            t.add(row,tag)
        h=t.extra[start:]
        print(factor,'extrema',k,'new',len(h),'old conflicts',sum(dot(e,old)for tag,e in h))
        result[l.name]=dict(rows=k,extra=[(tag,list(bits(e)))for tag,e in h])
    print('lock',lock(t))
    (CERT/'leftchart.json').write_text(json.dumps(result,indent=1)+'\n')
if __name__=='__main__':scan()
