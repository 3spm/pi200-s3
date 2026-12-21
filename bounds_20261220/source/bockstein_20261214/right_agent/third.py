"""Project common E3 naturality for all four finite Hopf cofibers."""
from secondary import *
from uniform import points
from family import promoted,chart_rows
from d3flags import chart_value
from relations import nonlinear_compose

def closure(mats,guards=None):
    S=Affine()
    if guards:
        for x in guards:S.add(x)
    while True:
        for k,t in mats.items():mats[k]=[[S.reduce(x)for x in c]for c in t]
        old=len(S.pivots);count=0
        for (k,n,s),t in mats.items():
            v=mats.get((k,n-1,s+2))
            if not v:continue
            for c in nonlinear_compose(v,t,len(v[0])):
                for p in c:
                    if not p:continue
                    if any(x.bit_count()>1 for x in p):count+=1
                    else:S.add(sum(x or 1 for x in p))
        log('D2 squares rank',len(S.pivots),'nonlinear',count)
        if len(S.pivots)==old:break
    return S

def split_cols(m):
    for col in m:
        d=defaultdict(int)
        for i,x in enumerate(col):
            for v in bits(x):d[v]^=1<<i
        yield d

def extremes(m,image):
    v=symbols(m)
    if v.bit_count()<=8:
        a,b=None,[]
        for x in points(v):
            t=(basis if image else kernel)(evaluate(m,x))
            a=t if a is None else intersection(a,t)
            b=basis(b+t)
        return a,b
    cols=list(split_cols(m))
    if image:return [],basis(y for c in cols for y in c.values())
    return kernel([sum(y<<(v*64)for v,y in c.items())for c in cols]),units(len(cols))

class Third:
    def __init__(self,mats,P,left=160,high=29):
        self.m=mats;self.P=P
        self.tx,self.pt=promoted()
        self.chart=chart_rows()
        for x in json.loads((BASE/'swarm/core.json').read_text())['xor']:self.tx.add(int(x,16))
        self.piv={};self.new=[]
        self.count=Counter()
        self.alloc={}
        self.num=0
        for k in tags:
            for n in range(max(left,162+k),204):
                for s in range(13,high+1):
                    z,b=self.source(k,n,s),self.target(k,n-1,s+3)
                    self.alloc[k,n,s]=(self.num,len(z),len(b))
                    self.num+=len(z)*len(b)
        log('allocated',self.num,len(self.alloc))
    @cache
    def spaces(self,k,n,s):
        x=extremes(self.m[k,n,s],False)
        y=extremes(self.m[k,n+1,s-2],True)
        return x,y
    @cache
    def source(self,k,n,s):
        z,b=self.spaces(k,n,s)
        # Retain all ubiquitous source cycles and impose common boundaries separately.
        return Quotient([],z[0])
    @cache
    def target(self,k,n,s):
        z,b=self.spaces(k,n,s)
        return Quotient.from_spaces(b[1],units(self.P.dim2(k,n,s)))
    def eq(self,key,x,h):
        start,d,t=self.alloc[key]
        return {start+i*t+j for i in bits(x)for j in bits(h)}
    def add(self,v,r,tag):
        self.count[tag[0]]+=1
        while v:
            p=max(v);v.remove(p)
            if p not in self.piv:
                self.piv[p]=(tuple(v),r)
                return
            w,q=self.piv[p];r^=q;v.symmetric_difference_update(w)
        if r and self.tx.add(r):
            if dot(r,self.pt):log('point conflict',tag,list(bits(r))[:15])
            self.new.append([tag,hex(r)])
    def match(self):
        for key,(start,d,t) in self.alloc.items():
            k,n,s=key
            src=self.source(*key);target=self.target(k,n-1,s+3)
            z,b=self.spaces(k,n-1,s+3)
            B=self.spaces(*key)[1][0]
            for v in B:
                if not src.solver.contains(v):continue
                x=src.project(v)
                for h in units(t):self.add(self.eq(key,x,h),0,('boundary',k,n,s,v,h))
            for e in annihilator(z[1]+b[1],self.P.dim2(k,n-1,s+3)):
                h=sum(dot(e,y)<<j for j,y in enumerate(target.reps))
                for x in units(d):self.add(self.eq(key,x,h),0,('cycle',k,n,s,x,h))
            r=self.chart.get(f'{n},{s}')
            if k or not r:continue
            X=intersection(src.reps,r['source_cycles'])
            E=intersection(r['quotient_tests'], annihilator(target.boundaries,r['target_dimension']))
            for u in X:
                x=src.project(u)
                for e in E:
                    h=sum(dot(e,y)<<j for j,y in enumerate(target.reps))
                    a=chart_value(r,u,e)
                    self.add(self.eq(key,x,h),a,('chart',n,s,u,e))
        log('match',len(self.piv),len(self.new))
    def commute(self,operations=mixedops):
        for name,op in operations():
            a,b,w,f,terms=op
            prev=len(self.new)
            for key,(start,d,t) in self.alloc.items():
                k,n,s=key
                nxt=b,n+w,s+f
                if k!=a or nxt not in self.alloc:continue
                src,dst=self.source(*key),self.source(*nxt)
                A=induce(src,dst,self.P.map(op,n,s))
                p=self.target(k,n-1,s+3)
                q=self.target(b,n+w-1,s+f+3)
                B=rows(induce(p,q,self.P.map(op,n-1,s+3)),len(q))
                for i,x in enumerate(A):
                    for j,h in enumerate(B):
                        if not x and not h:continue
                        self.add(self.eq(key,1<<i,h)^self.eq(nxt,x,1<<j),0,(name,n,s,i,j))
            log(name,len(self.piv),len(self.new)-prev)
    def write(self,name):
        rec=dict(scope='Uniform linear consequences of actual Hopf cofiber sources on the inherited filtered right-composition premises.',xor=[x for tag,x in self.new],notes='D3 naturality for simultaneous finite-source coefficients, ordinary plus Moore/eta/nu/sigma. See right_agent/third.py.')
        (BASE/'swarm'/f'{name}.json').write_text(json.dumps(rec,indent=1))
        (HERE/f'{name}_rows.json').write_text(json.dumps(dict(rows=self.new,count=self.count),indent=1))
        log('wrote',len(self.new),'point differences',sum(dot(int(x,16),self.pt)for tag,x in self.new))
    def lock(self):
        for n in (200,201):
            for s in range(12,34):
                r=self.chart.get(f'{n},{s}')
                if not r:continue
                for x,c in zip(r['source_cycles'],r['columns_hex']):
                    for t,v in zip(r['quotient_tests'],c):
                        a=int(v,16)
                        try:self.tx.add(a^dot(a,self.pt))
                        except ValueError:log('lock failed',n,s,x,t);return False
        log('lock passed');return True
def build():
    with ZipFile(HOME_ZIP)as z:P=Primary(z)
    with gzip.open(HERE/'coefs.pkl.gz','rb') as f:mats,ids=pickle.load(f)
    S=closure(mats)
    T=Third(mats,P)
    T.match();T.commute()
    return T
if __name__=='__main__':
    T=build()
    T.write('hidden_right');T.lock()
