"""Uniform third differential between two fixed subquotients.

Use the intersection of cycles modulo common boundaries as domain P and
the sum of cycles modulo the sum of boundaries as target Q. For each point
there are natural maps P -> E3 -> Q. They need not be isomorphisms.
"""
from tertiary import *
from uniform import points
from moore import symbols

def extremes(mat,image):
    meet,join=None,[]
    mask=symbols(mat)
    assert mask.bit_count()<=16
    for pt in points(mask):
        v=(basis if image else kernel)(evaluate(mat,pt))
        meet=v if meet is None else intersection(meet,v)
        join=basis(join+v)
    return meet,join

class Common(Tertiary):
    @cache
    def spaces(self,k,n,s):
        b=extremes(self.actions.d(k,n+1,s-2),True)
        z=extremes(self.actions.d(k,n,s),False)
        return tuple(Quotient.from_spaces(a,v) for a,v in zip(b,z,strict=True))

    def P(self,*key):return self.spaces(*key)[0]
    def Q(self,*key):return self.spaces(*key)[1]

    def allocate(self,kind,n,s):
        d=len(self.P(kind,n,s))
        h=len(self.Q(kind,n-1,s+3))
        self.matrix[kind,n,s]=[[1<<(self.num+i*h+j+1) for j in range(h)] for i in range(d)]
        self.num+=d*h


    def match(self):
        for (kind,n,s),matrix in self.matrix.items():
            if kind!='U':continue
            r=self.chart.get(f'{n},{s}')
            if not r:continue
            a=self.P('U',n,s)
            t=self.Q('U',n-1,s+3)
            assert all(dot(v,test)==0 for v in t.boundaries for test in r['quotient_tests'])
            dual=[sum(dot(test,v)<<i for i,v in enumerate(t.reps)) for test in r['quotient_tests']]
            for x, col in zip(r['source_cycles'],r['columns_hex'],strict=True):
                y=combination(matrix,a.project(x),len(t))
                for k,(test,v) in enumerate(zip(dual,col,strict=True)):
                    self.add(pol(y,test)^int(v,16),('chart',n,s,x,r['quotient_tests'][k]))

    def commute(self,keys=TYPES):
        for key in keys:
            u,v,i,j=TYPES[key]
            for (kind,n,s),d in self.matrix.items():
                if kind!=u or (v,n+i,s+j) not in self.matrix:continue
                e=self.matrix[v,n+i,s+j]
                a=induce(self.P(u,n,s),self.P(v,n+i,s+j),self.actions.get(key,n,s))
                b=induce(self.Q(u,n-1,s+3),self.Q(v,n+i-1,s+j+3),self.actions.get(key,n-1,s+3))
                h=len(self.Q(v,n+i-1,s+j+3))
                bt=rows(b,h)
                for l,(ax,dx) in enumerate(zip(a,d,strict=True)):
                    x=left_compose(bt,dx)
                    y=combination(e,ax,h)
                    for z,(vx,vy) in enumerate(zip(x,y,strict=True)):
                        self.add(vx^vy,(key,n,s,l,z))



    def add_known(self):
        def val(n,s,x):
            t=self.Q('U',n-1,s+3)
            return combination(self.matrix['U',n,s],self.P('U',n,s).project(x),len(t))
        for v in val(200,34,6):self.add(v,('through10',))
        p=self.Q('U',199,36)
        assert not any(x&128 for x in p.boundaries)
        self.add(pol(val(200,33,128),sum(((v>>7)&1)<<j for j,v in enumerate(p.reps)))^1,('out33',))

    def report(self):
        print('new variables',self.num-self.external,'equations',sum(self.count.values()),'independent',sum(self.admissible.values()))
        print('Additional projected equations',len(self.extra),'point violations',sum(dot(eq,self.point) for _,eq in self.extra))
        z=self.system.extend(self.point)
        print('difference',list(bits((z^self.point)&((1<<6383)-1)))[:30])
        return z

def build(m=None,**kw):
    if m is None:m=constrained(OUT)[0]
    t=Common(m.at(1),**kw)
    t.match()
    t.commute()
    t.add_known()
    return t

if __name__=='__main__':
    t=build()
    z=t.report()
    print('added terms',[(tag,list(bits(eq))[:8]) for tag,eq in t.extra if dot(eq,t.point)][:15])
