from moore import symbols
from leftchart import *
from common import build
from leftjoin import left_equations
from actions import Actions
class R(Operation):
    def __init__(self,m,tag='r16'):
        self.w,self.f=-1,0
        self.name=tag
        self.path=BASE/'left'/(tag+'.txt')
        self.a,self.r=read(self.path)
        self.d=degrees()
        self.m=m
    def sym(self,n,s):return self.mat(n,s)
    def get(self,n,s):return evaluate(self.mat(n,s),1)
def combined():
    a=Affine()
    for name in ['core','mixed','fiber_check']:
        for x in json.loads((BASE/f'swarm/{name}.json').read_text())['xor']:a.add(int(x,16))
    return a
def check(r):
    A=Actions(r.m);l=Operation(1,1)
    totals=Counter()
    for n in range(193,204):
        for s in range(12,41):
            a=r.get(n,s);b=r.get(n+1,s+1);h=A.get('U1',n,s)
            def test(name,prod,tgt,x,y):
                totals[name]+=rank([i^j for i,j in zip(prod,tgt)])
                assert prod==tgt or symbols(x)|symbols(y),(name,n,s,prod,tgt)
            test('RH',compose(b,A.get('U2',n,s)),h,r.mat(n+1,s+1),[])
            test('HR',compose(A.get('U2',n-1,s),a),h,r.mat(n,s),[])
            test('LR',compose(evaluate(l.mat(n-1,s),1),a),h,r.mat(n,s),l.mat(n-1,s))
            test('RL',compose(b,evaluate(l.mat(n,s),1)),[0]*len(h),r.mat(n+1,s+1),l.mat(n,s))
    print('R variables',r.r,totals)
def rrun():
    m,q=constrained(CERT/'region.json.gz')
    t=build(m,left=194)
    r=R(m)
    check(r)
    a=combined()
    print('before',len(a.pivots))
    t.system.pivots.update(a.pivots)
    orig=len(t.extra)
    for v,tag in r.rows(t.chart):t.add(v,tag)
    for v,tag in left_equations(t,r,'R',-1,0):t.add(v,tag)
    print('R ordinary projected',len(t.extra)-orig)
    path=next(CERT.glob('left-hidden-r16-8*.json'))
    for label,v in json.loads(path.read_text())['extra']:
        t.add(int(v,16),('R hidden',*label))
    print('R full projected',len(t.extra)-orig)
    z=a.extend(t.point)
    for tag,v in t.extra[orig:]:
        if dot(z,v):print('changed',tag,list(bits(v))[:10])
    obj=dict(scope='conditional on filtered realization of lambda_1 H_3',xor=[hex(v) for tag,v in t.extra[orig:]],poly=[])
    (BASE/'swarm/r_join.json').write_text(json.dumps(obj,indent=1)+'\n')
    print('endpoint',lock(t))
if __name__=='__main__':rrun()
