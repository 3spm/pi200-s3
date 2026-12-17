"""Read the linear functional for left multiplication by lambda_1."""
from actions import *
from moore import symbols

def read(path=BASE/'left/eta12.txt'):
    mat={}
    out={0:1}
    d=0
    for line in path.read_text().splitlines():
        i,n,s,j,k,*terms=map(int,line.split())
        if not terms:
            d+=1
            e=1<<d
        else:
            assert terms.pop()==i
            e=0
            for x in terms:e^=out[x]
        out[i]=e
        mat.setdefault((n,s),{})[j,k]=e
    return mat,d

class Left:
    def __init__(self,m,path=BASE/'left/eta12.txt'):
        self.m=m
        self.mat,self.d=read(path)
        self.a=Actions(m)
    @cache
    def sym(self,n,s):
        v=self.mat.get((n,s),{})
        return [[v[j,k] for j in range(self.m.data.dim[n+1,s+1])] for k in range(self.m.data.dim[n,s])]
    def get(self,n,s,z=1):
        return evaluate(self.sym(n,s),z)
    def act(self,p,n,s,z=1):
        return induce(p.u(n,s),p.u(n+1,s+1),self.get(n,s,z))
    def commutator(self,p,n,s,z=1):
        return [i^j for i,j in zip(compose(self.get(n-1,s+2,z),p.ordinary(n,s)),compose(p.ordinary(n+1,s+1),self.get(n,s,z)),strict=True)]

if __name__=='__main__':
    import sys
    m,q=constrained(OUT);p=m.at(1)
    l=Left(m,BASE/('left/eta'+sys.argv[1]+'.txt'))
    print('vars',l.d)
    for n in range(194,204):
        c=Counter()
        for s in range(12,43):
            mat=l.sym(n,s)
            a=l.get(n,s)
            e=l.a.get('U2',n,s)
            c['free']+=sum(x>1 for col in mat for x in col)
            c['diff']+=rank([x^y for x,y in zip(a,e,strict=True)])
            c['rkL']+=rank(a)
            c['rkH']+=rank(e)
            c['fail']+=rank(l.commutator(p,n,s))
        print(n,dict(c))
    for s in range(12,37):
        if any(l.get(199,s)+l.get(200,s)) or symbols(l.sym(199,s))|symbols(l.sym(200,s)):
            print(s,symbols(l.sym(199,s)).bit_count(),l.get(199,s),symbols(l.sym(200,s)).bit_count(),l.get(200,s))
