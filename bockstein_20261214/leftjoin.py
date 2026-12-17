"""Naturality in the two unchosen families. Keep common input
vectors and output tests on which the left maps are constant."""
from leftops import *
from common import build,pol,Common

def constant(cols):
    # Return combinations of the columns with no variable dependence,
    # and all rows annihilating the output variations.
    v=[0]*len(cols)
    h=len(cols[0]) if cols else 0
    span=[]
    size=max((x.bit_length() for c in cols for x in c),default=0)+1
    for i,col in enumerate(cols):
        v[i]=sum((x&~1)<<(j*size) for j,x in enumerate(col))
        terms={}
        for j,x in enumerate(col):
            for e in bits(x&~1):terms[e]=terms.get(e,0)|(1<<j)
        span+=list(terms.values())
    return kernel(v),basis(span)

def left_equations(t,l,tag='etaL',w=1,f=1):
    for (K,n,s),d in t.matrix.items():
        if K!='U' or (K,n+w,s+f) not in t.matrix:continue
        a,b=t.P(K,n,s),t.P(K,n+w,s+f)
        c,e=t.Q(K,n-1,s+3),t.Q(K,n+w-1,s+f+3)
        M=l.sym(n,s)
        N=l.sym(n-1,s+3)
        inputs,_=constant(M)
        _,ambiguity=constant(N)
        xmat=l.get(n,s)
        ymat=l.get(n-1,s+3)
        # Include source boundaries. Some Bcap cycles are permanent even
        # when the selected lift to the domain of a right operation varies.
        src=intersection(a.boundaries+a.reps,inputs)
        impossible=annihilator(b.boundaries+b.reps,len(N) if False else l.m.data.dim[n+w,s+f])
        filt=[sum(dot(test,apply(xmat,x))<<i for i,x in enumerate(src)) for test in impossible]
        src=compose(src,annihilator(filt,len(src)))
        tests=annihilator(ambiguity+e.boundaries,l.m.data.dim[n+w-1,s+f+3])
        invalid=[sum(dot(test,y)<<i for i,test in enumerate(tests)) for y in compose(ymat,c.boundaries)]
        tests=compose(tests,annihilator(invalid,len(tests)))
        for x in src:
            y=apply(xmat,x)
            u=combination(d,a.project(x),len(c))
            v=combination(t.matrix[K,n+w,s+f],b.project(y),len(e))
            for r in tests:
                alpha=pol(u,sum(dot(r,z)<<i for i,z in enumerate(compose(ymat,c.reps))))
                beta=pol(v,sum(dot(r,z)<<i for i,z in enumerate(e.reps)))
                yield alpha^beta,(tag,n,s,x,y,r)

def lock(t,z=1):
    # The promoted no-additional-loss endpoint values. Incompatibility
    # signals a search task, not a proof of any additional loss.
    old=t.point
    for n in [200,201]:
        for s in range(12,33):
            r=t.chart[f'{n},{s}']
            for x,col in zip(r['source_cycles'],r['columns_hex']):
                for y,e in zip(r['quotient_tests'],col):
                    v=int(e,16)
                    try:t.add(v^dot(v,old),('lock',n,s,x,y))
                    except ValueError:
                        print('conflict',n,s,x,y)
                        return False
    return True

def run():
    m,q=constrained(OUT)
    t=build(m,left=194)
    l=Left(m,BASE/'left/eta21.txt')
    print('unknown parameters on L',l.d)
    print('start',len(t.extra))
    old=t.system.extend(t.point)
    old_count=len(t.extra)
    for eq,tag in left_equations(t,l):t.add(eq,tag)
    z=t.report()
    print('new',len(t.extra)-old_count,t.count['etaL'],t.admissible['etaL'])
    for tag,e in t.extra[old_count:]:
        if dot(e,old):print(tag,list(bits(e))[:16])
    print('lock',lock(t))

if __name__=='__main__':run()
