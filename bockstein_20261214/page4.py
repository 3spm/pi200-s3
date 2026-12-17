"""An explicit d3 completion, quotient matrices on E4, and filtered-rank data.
The calculated point exhibits an assignment in the stated subsystem only.
"""
import gzip, hashlib, json
from functools import cache
from collections import Counter
from actions import TYPES
from binary import *
from inputs import BASE, ROOT, CERT, PROMOTED
from tertiary import default, Tertiary
from moore import evaluate


class Higher:
    def __init__(self,t,e):
        self.t=t
        self.p=t.p
        self.e=e

    def d(self,K,n,s):
        if s>=12:
            return self.e[K,n,s]
        assert 9<=s<12 and 200<=n<=202
        # Explicitly checked below.
        return []

    @cache
    def space(self,K,n,s):
        u=self.t.space(K,n,s)
        return homology(len(u),self.d(K,n,s),self.d(K,n+1,s-3))

    @cache
    def beta(self,n,s):
        s0=self.space('M',n,s)
        s1=self.space('M',n-1,s)
        u=self.space('U',n,s)
        k=induce(s0,u,self.p.k(n,s))
        j=induce(u,s1,self.p.j(n,s))
        beta=induce(s0,s1,self.p.beta(n,s))
        assert beta==compose(j,k)
        return beta

    def rows(self,fs):
        out=[]
        for s in fs:
            co=self.space('M',200,s)
            incoming,outgoing=self.beta(201,s),self.beta(200,s)
            h=homology(len(co),outgoing,incoming)
            numbers=[len(co),rank(incoming),rank(outgoing),len(h)]
            assert numbers[0]==sum(numbers[1:])
            assert numbers[2]<=len(self.space('U',200,s))
            out.append(dict(s=s,report=numbers,incoming=incoming,outgoing=outgoing,
                            beta_kernel=kernel(outgoing), beta_image=h.boundaries, beta_H=h.reps,
                            spaces={f'{k}{n}':dict(bounds=self.space(k,n,s).boundaries,
                                    reps=self.space(k,n,s).reps)
                                for k in ['M','U'] for n in [199,200,201]}))
        return out


def low_check(m):
    data=m.data
    f9=CERT/'low_boundary.json'
    path=BASE/'primary/rows9.txt'
    if path.exists():
        rows=[list(map(int,line.split())) for line in path.read_text().splitlines()
            if 209<=int(line.split()[1])<=212]
        f9.write_text(json.dumps(dict(source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),rows=rows),indent=1)+'\n')
    lines=json.loads(f9.read_text())['rows']
    assert [r[1] for r in lines]==list(range(209,213))
    assert all(a==0 and b==c for s,t,a,b,c,*rest in lines)
    for n in range(200,204):
        assert data.dim[n,10]==0
        if n>200:assert data.dim[n,11]==0
    assert data.dim[200,11]==1 and 1 in data.m[200,11,0][0]
    # k is injective on M(200,11) at E2 because the top cell is absent.
    return True


def balanced(t):
    # Level-specific choices keeping the previously known d3 losses.
    p=t.p
    linked=int(json.loads((CERT/'linked_point.json').read_text())['assignment'],16)
    for i in [220,923,950,2343,2364,2381,2407,2433,2443,2458,2459,2472,2474]:
        t.point ^= (t.point^linked)&(1<<i)
    t.point=(t.point|(1<<2276)) & ~(1<<2277)
    t.add(1<<2277,("n27",))
    t.add(1<<2276|1,("n27",))
    for i in [923,950,2458,2364,2343,2472]:
        assert t.point>>i&1
        t.add((1<<i)^1,('linked',i))
    t.add((1<<2381)^1,('out31',))
    t.point|=1<<2381
    t.add((1<<2407)^1,('in17',))
    t.point|=1<<2407
    for i in (2433,2438,2443,2448):
        v=int(i in (2433,2443))
        t.add((1<<i)^v,('second23',))
        t.point=(t.point&~(1<<i))|(v<<i)
    for x in t.matrix['U',200,34][0]:t.add(x,('f34',))
    t.add(t.matrix['U',200,33][p.u(200,33).project(128).bit_length()-1][3]^1,('f33',))
    t.add(t.matrix['U',201,35][p.u(201,35).project(128).bit_length()-1][1]^1,('f38',))
    for n in (200,201):
        for s in range(12,33):
            for col in t.chart[f'{n},{s}']['columns_hex']:
                for a in col:
                    x=int(a,16)
                    t.add(x^dot(x,t.point),('retain',n,s))
    for i in [3128,3129,3362,3363]:
        t.add((1<<i)^((t.point>>i)&1),('OR',i))
    # A coefficient entry free in the displayed linear subsystem enforces the final M square.
    assert 13528 not in t.system.pivots
    z=t.system.extend(t.point|(1<<13528))
    assert all(not dot(x,z) for x in t.system.pivots.values())
    return z


def verify(t,mat):
    count,squares=t.square(mat)
    assert not squares, squares
    counter=Counter()
    p=t.p
    for key,(a,b,i,j) in TYPES.items():
        for (kind,n,s),d in mat.items():
            if kind!=a or (b,n+i,s+j) not in mat:continue
            e=mat[b,n+i,s+j]
            x=t.actions.induced(p,key,n,s)
            y=t.actions.induced(p,key,n-1,s+3)
            assert compose(e,x)==compose(y,d)
            counter[key]+=1
    return dict(squares=count,action_squares=counter)


def evaluate_all(t,z,point):
    relations=json.loads((ROOT/PROMOTED/'relations.json').read_text())
    return dict(difference_bits=list(bits((z&((1<<6383)-1))^point)),
                projected_failures=sum(dot(z,int(x,16)) for x in relations['all_joint_relations_hex']))


def run():
    t=default()
    low_check(t.p.moore)
    violations=[[list(tag),list(bits(e))] for tag,e in t.extra if dot(e,t.point)]
    pre=dict(secondary_point=hex(t.p.point), constraints=t.count.copy(), added=t.admissible.copy(),
             new_on_old=len(t.extra), promoted_conflicts=violations)
    z=balanced(t)
    e=t.evaluate(z)
    check=verify(t,e)
    h=Higher(t,e)
    rows=h.rows(range(12,43))
    groups={}
    for a,b in [(14,24),(12,26),(12,32),(12,36),(12,42)]:
        groups[f'{a}-{b}']=list(map(sum,zip(*(row['report'] for row in rows if a<=row['s']<=b))))
    summary=evaluate_all(t,z,t.point)
    print('E4 ranks',groups,'checks',check,'relative',summary)
    obj=dict(scope='One simultaneous point of the stated necessary subsystem. Other nonlinear and comparison constraints not assumed verified.',
             order=['E4_M_200','incoming_beta','outgoing_beta','H_beta'],point=hex(z),
             pre=pre, replay=check,summary=summary,groups=groups,rows=rows,
             d3=[[*key,mat]for key,mat in e.items()])
    (CERT/'page4.json').write_text(json.dumps(obj,indent=1)+'\n')


if __name__=='__main__':run()
