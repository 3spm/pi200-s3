"""Build a necessary Moore-source and ordinary d3 system on exact E3 subquotients."""
import json
from collections import Counter
from functools import cache
from binary import *
from family import Affine, promoted, chart_rows, constrained
from high_source import OUT
from inputs import CERT
from moore import combination, evaluate, left_compose
from actions import Actions,TYPES

def low(new):
    return new & -new

def pol(coeff,test):
    v=0
    for k in bits(test):v^=coeff[k]
    return v


class Tertiary:
    def __init__(self, p, left=195, right=203, low=12, high=42, free=6382):
        self.p = p
        self.matrix = {}
        self.system,self.point = promoted()
        self.chart=chart_rows()
        self.actions=Actions(p.moore)
        self.num=free
        self.external=free
        self.rows=[]
        self.count=Counter()
        self.admissible=Counter()
        self.extra=[]
        for kind in ('U','M'):
            for n in range(left,right+1-(kind=='M')):
                for s in range(low, high+1):
                    self.allocate(kind,n,s)
        self.goal=0

    @cache
    def space(self,kind,n,s):
        return (self.p.u if kind=='U' else self.p.space)(n,s)

    def allocate(self,kind,n,s):
        d=len(self.space(kind,n,s))
        h=len(self.space(kind,n-1,s+3))
        self.matrix[kind,n,s]=[[1<<(self.num+i*h+j+1) for j in range(h)] for i in range(d)]
        self.num+=d*h

    def add(self,eq,tag):
        name=tag[0]
        self.count[name]+=1
        if not eq:return
        orig=eq
        while eq>1:
            i=eq.bit_length()-1
            if i not in self.system.pivots:
                if i<=self.external:self.extra.append((tag,eq))
                self.system.pivots[i]=eq
                self.admissible[name]+=1
                self.rows.append((tag,orig))
                return
            eq^=self.system.pivots[i]
        if eq:
            raise ValueError(('inconsistent',tag))

    def match(self):
        for (kind,n,s),matrix in self.matrix.items():
            if kind!='U':continue
            r=self.chart.get(f'{n},{s}')
            if not r:continue
            a=self.space('U',n,s)
            t=self.space('U',n-1,s+3)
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
                a=self.actions.induced(self.p,key,n,s)
                b=self.actions.induced(self.p,key,n-1,s+3)
                h=len(self.space(v,n+i-1,s+j+3))
                bt=rows(b,h)
                for l,(ax,dx) in enumerate(zip(a,d,strict=True)):
                    x=left_compose(bt,dx)
                    y=combination(e,ax,h)
                    for z,(vx,vy) in enumerate(zip(x,y,strict=True)):
                        self.add(vx^vy,(key,n,s,l,z))

    def reduced(self):
        @cache
        def expand(x):
            return self.system.reduce(x)
        return {k:[[expand(x) for x in c] for c in d] for k,d in self.matrix.items()}

    def specialize(self,point=None):
        count=Counter()
        if point is None:point=self.point
        fixed=Affine()
        fixed.pivots=self.system.pivots.copy()
        for i in range(1,self.external+1):
            if fixed.add((1<<i)^((point>>i)&1)):count['external']+=1
        self.system=fixed
        return count

    def evaluate(self,point):
        return {key:evaluate(mat,point) for key,mat in self.matrix.items()}

    def square(self,mats):
        failures={}
        count=Counter()
        for (kind,n,s),cols in mats.items():
            key=kind,n-1,s+3
            if key not in mats:continue
            sq=compose(mats[key],cols)
            count[kind]+=len(sq)
            if any(sq):failures[kind,n,s]=sq
        return count,failures

    def analyze(self):
        print('variables',self.num-self.external,'constraints',sum(self.count.values()),'ranks',dict(self.admissible),
              'new on old',len(self.extra))
        print('new old constraints incompatible with promoted',
              [tag for tag,eq in self.extra if dot(eq,self.point)][:25])
        try:self.specialize()
        except ValueError:
            print('Cannot use promoted with current secondary assignment')
            return
        p=self.system.extend()
        e=self.evaluate(p)
        count,fails=self.square(e)
        print('commuting solution',dict(count),'unrepaired squares',len(fails),list(fails)[:15])
        return e


def default(point=1):
    m,constraints=constrained(OUT)
    p=m.at(point)
    t=Tertiary(p)
    t.match()
    t.commute(['U1','U2','U4','U8','k','j','M1','M2','M4','M8','extension','coextension'])
    return t


if __name__=='__main__':
    model=default()
    model.analyze()
