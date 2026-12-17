"""Finite-dimensional lift selection and filtered rank accounting over F2.
Columns and rows are little-endian integer masks. No third-party libraries.
"""
from pathlib import Path
import sys
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'bockstein_20261214'))
from binary import (rank,apply,dot,compose,kernel,units,intersection,Solver,
                    basis,complement,annihilator)
if not __debug__:raise RuntimeError("Assertions must be enabled")

def project(vectors,denominator):
    """Linear quotient, retaining an actual lift of each independent vector."""
    S=Solver(basis(denominator))
    piv=[]
    for i,x in enumerate(vectors):
        if S.append(x):piv.append(i)
    return piv

def exact_lift(defects,correction,earlier=()):
    """Basis of all input combinations liftable modulo earlier boundaries.
    Each tuple gives (input, compensating correction, earlier boundary).
    All masks refer to the lists supplied. Redundant columns are permitted.
    """
    d,k,b=list(defects),list(correction),list(earlier)
    S=Solver(k+b+d)
    out=[]
    for z in S.kernel:
        u=(z>>(len(k)+len(b)))
        if not u:continue
        v=z&((1<<len(k))-1)
        w=(z>>len(k))&((1<<len(b))-1)
        assert apply(d,u)^apply(k,v)==apply(b,w)
        out.append((u,v,w))
    assert rank([u for u,v,w in out])==len(out)==len(d)-rank(k+b+d)+rank(k+b)
    return out

def uniform_loss(possible,detector,previous,removable):
    """Unknown defects in possible, mapping to previous under detector.
    Every direction in removable is a correction up to an earlier boundary.
    """
    possible=list(possible)
    assert all(x>>len(detector)==0 for x in possible)
    sols=exact_lift(compose(detector,possible),[],previous)
    residues=basis([apply(possible,u)for u,_,_ in sols])
    piv=project(residues,removable)
    return residues,[residues[i]for i in piv]

def test(P,v):
    return sum(dot(x,v)<<i for i,x in enumerate(P))

def quotient(P,candidates,ambiguity=()):
    return len(project([test(P,x) for x in candidates],[test(P,x) for x in ambiguity]))

def cut(caps,targets,edges,certificate=False):
    """Integral transport with shared source caps. Return matched flow/mincut."""
    from collections import deque
    S,T=('start',),('end',)
    orig={}
    for i,c in caps.items():orig[S,('i',i)]=c
    for (i,t),c in edges.items():
        assert i in caps and t in targets
        orig[('i',i),('t',t)]=c
    for t,c in targets.items():orig[('t',t),T]=c
    adj={v:[] for v in [S,T]}
    cap=dict(orig)
    for (i,j),c in orig.items():
        assert type(c)==int and 0<=c
        adj.setdefault(i,[]).append(j)
        adj.setdefault(j,[]).append(i)
        cap[j,i]=0
    flow=0
    while True:
        q=deque([S]);parent={S:None}
        while q and T not in parent:
            i=q.popleft()
            for j in adj[i]:
                if j not in parent and cap[i,j]:
                    parent[j]=i
                    q.append(j)
        if T not in parent:break
        seg=[];v=T
        while v!=S:
            u=parent[v]
            seg.append((u,v));v=u
        a=min(cap[e]for e in seg)
        flow+=a
        for u,v in seg:
            cap[u,v]-=a
            cap[v,u]+=a
    crossing=[e for e in orig if e[0]in parent and e[1]not in parent]
    assert sum(orig[e]for e in crossing)==flow
    if not certificate:return flow
    return {'max_flow':flow,'cut':[(u,v,orig[u,v])for u,v in crossing],
            'nonzero_flow':[(u,v,cap[v,u])for u,v in orig if cap[v,u]]}

def min_joint_rank(blocks,relations=()):
    """Exact minimum of the sum of ranks of affine matrix blocks.
    blocks[b][j][i] is a mask for the (i,j) entry. Bit 0 is the
    constant. Every relation mask must evaluate to zero. Use common
    parameter indices across blocks. Return a minimizing assignment.
    """
    from family import Affine
    from moore import evaluate
    blocks=[list(x)for x in blocks]
    for m in blocks:
        assert len({len(c)for c in m})<=1 and all(x>=0 for c in m for x in c)
    A=Affine()
    for r in relations:A.add(r)
    best=[sum(len(m)for m in blocks)+1,None]
    nodes=[0]
    def split(A,eq):
        B=Affine()
        B.pivots.update(A.pivots)
        assert B.add(eq)
        return B
    def descend(A):
        nodes[0]+=1
        z=A.extend()
        ranks=[rank(evaluate(m,z)) for m in blocks]
        value=sum(ranks)
        if value<best[0]:best[:]=[value,z]
        # For each block get a guaranteed rank from the image of fixed
        # linear combinations of the columns. Branch on one projected bit.
        forced=0
        choice=None
        cost=None
        for m in blocks:
            if not m:continue
            C=[[A.reduce(x)for x in col]for col in m]
            n=max([1]+[x.bit_length()for col in C for x in col])
            variable=[sum((x&~1)<<(n*i)for i,x in enumerate(col))for col in C]
            raw_constants=evaluate(C,1)
            known=basis(compose(raw_constants,kernel(variable)))
            forced+=len(known)
            if forced>=best[0]:return
            for h in annihilator(known,len(m[0])):
                for col in C:
                    x=0
                    for i,a in enumerate(col):
                        if h>>i&1:x^=a
                    if x>1 and (cost is None or x.bit_count()<cost):
                        choice,cost=x,x.bit_count()
        if forced>=best[0]:return
        assert choice is not None
        descend(split(A,choice))
        if best[0]>forced:descend(split(A,choice^1))
    descend(A)
    assert best[1] is not None
    return best[0],best[1],nodes[0]

def run_tests():
    from random import Random
    from moore import evaluate
    rng=Random(197)
    for _ in range(120):
        ms=[[[rng.randrange(32)for _ in range(3)] for _ in range(3)]for _ in range(2)]
        truth=rng.randrange(1,32,2)
        rel=[v^dot(v,truth)for v in (rng.randrange(32),rng.randrange(32))]
        a,z,_=min_joint_rank(ms,rel)
        expected=min(sum(rank(evaluate(m,w)) for m in ms)for w in range(1,32,2)
                     if not any(dot(w,e)for e in rel))
        assert a==expected and not any(dot(z,e) for e in rel)
        assert sum(rank(evaluate(m,z))for m in ms)==expected
        d,k,b=([rng.randrange(16) for _ in range(size)]for size in (5,2,2))
        x=exact_lift(d,k,b)
        assert all(Solver([a for a,_,_ in x]).contains(u)==Solver(k+b).contains(apply(d,u))for u in range(32))
        caps={i:rng.randrange(6)for i in range(3)}
        targets={i:rng.randrange(6)for i in range(4)}
        e={(i,j):rng.randrange(3)for i in caps for j in targets}
        assert cut(caps,targets,e)==min(sum(caps[i]for i in caps if not s[i])+
            sum(min(t,sum(e[i,j]for i in caps if s[i]))for j,t in targets.items())
            for s in product((0,1),repeat=3))
    print('PASS: 120 exhaustive cross-checks each on lift selection, shared rank and flow.')
if __name__=='__main__':run_tests()
