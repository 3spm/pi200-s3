"""Replay the two simultaneous next symbols used to eliminate one double.
Run python3 -B batch_20261215/fiber/v17.py.  The optional argument is
the path to Pi200-work-log.zip.  No generated pickles are inputs.
"""
import sys,json,hashlib
from collections import defaultdict
from functools import cache
from zipfile import ZipFile
import mixed17 as m
from mixed17 import HERE,A,h,bits,raw,xor
from binary import apply,units,kernel,rank,dot,Solver,compose
from inputs import HOME_ZIP
if not __debug__:raise RuntimeError("Run with assertions enabled")

class Inputs:
    def __init__(self,z):
        self.z=z
        self.sha={l[66:]:l[:64]for l in z.read('SHA256SUMS').decode().splitlines()}
        self.used={}
    def read(self,path):
        x=self.z.read(path)
        self.used[path]=hashlib.sha256(x).hexdigest()
        assert self.used[path]==self.sha[path],path
        return x

def columns(d,Q,D,n,s,t=1):
    ans=[0]*len(Q[n,s])
    for q in Q[n+d-1,s+1]:
        for p,a,e in D[q]:
            if e==d and t>>A.base[e].index(a)&1:ans[p[2]]^=1<<q[2]
    return ans

def M(n,s,d,t=1):return columns(d,m.Q,m.QD,n+4,s+1,t)
def U(n,s,d,t=1):return columns(d,m.P,m.PD,n,s,t)
def qcols(n,s,d=0,skip=()):
    # The mixed witnesses below prove scalar 1983 vanishes.
    cols=[]
    for p in m.P[n,s]:
        col=0
        for q in m.Q[n+d,s]:
            t=m.c(q,p)-{1983}
            if t and p[2] not in skip:
                assert t=={0}
                col^=1<<q[2]
        cols.append(col)
    return cols

def no_path(D,n,s,i,q):
    return all(p!=(n,s,i) for g,b,e in D[q] for p,a,f in D[g])
def no_mixed(q,z):
    g=q[0]+1-z[0]
    assert not any(m.c(p,z,r)for p,a,e in m.QD[q]if e<=g for r in range(len(A.base[g-e])))
    assert not any(zz==z for p,a,e,t in m.cs(q,g-1)for zz,b,h in m.PD[p])

def goals():
    forms=m.solve()
    def add(label,row):
        forms.append((label,{0:set(row)}))
    for i in (0,1,2,4):
        add(('H196',i),[raw('m',196,15,1,i,j)for j in (0,1)])
    for i in range(len(m.Q[201,16])):
        add(('d197',i),[raw('m',197,15,0,i,j)for j in (0,1)])
    for i in range(len(m.Q[200,16])):
        add(('d196',i),[raw('m',196,15,0,i,1)])
    for j in range(len(m.Q[197,16])):
        add(('H193',j),[raw('m',193,13,1,4,j)])
    for j in [2,5]:
        add(('eta197',j),[raw('m',197,14,2,2,j)])
    for i in (0,1,3,4):
        for j in range(len(m.Q[201,19])):
            add(('d198',i,j),[raw('m',198,16,0,i,j)])
    return forms

def vk(k,q):
    if q is None:return ()
    ((t,r,j,*a),(n,s,i))=q
    assert r==s+2
    return (k,t+1-n,n,s,i,j,a[0]if a else 0)
def read_rows(z,tag,take):
    # Last variable is solved for in the archived triangular relations.
    # Read in reverse to visit only the required ancestors.
    data=z.read(h+'secondary_extension/'+tag+'_v8_28.json')
    i=len(data);rows={}
    while i>0:
        j=data.rfind(b'\n',0,i);line=data[j+1:i].strip().rstrip(b',');i=j
        if len(line)<4:continue
        k=line.rfind(b'[[')
        q=vk(tag,json.loads(line[k:-1]))
        if q not in take:continue
        row=tuple(vk(tag,x)for x in json.loads(line)[:-1])
        assert q not in rows
        rows[q]=row
        take.update(row)
    return rows
def secondaries(z):
    f=goals()
    take=set().union(*(v for _,row in f for v in row.values()))
    n=len(take)
    rows=read_rows(z,'m',take)|read_rows(z,'u',take)
    @cache
    def reduce(x):
        if x in rows:return frozenset(xor(reduce(y)for y in rows[x]))
        return frozenset([x])
    for label,ff in f:
        L={p:xor(reduce(k)for k in v)for p,v in ff.items()}
        L={p:v for p,v in L.items()if v}
        assert all(not isinstance(p,tuple)for p in L)
        # The two additional mixed witnesses are proved first in logical
        # order, without specializing any primary or secondary parameters.
        if label[0] in ('primary','secondary'):
            assert not L,(label,L)
        else:
            L.pop(1983,None)
            if 0 in L:
                L[0].discard(raw('m',174,10,0,2,0))
            assert not any(L.values()),(label,L)
    return dict(mixed_rows=106,mixed_witnesses=74,identities=len(f),
                secondary_entries=n,secondary_rows=len(rows))

def lin_certificate():
    root=HERE.parents[1]/'work/lower'
    names=('lin38.res','lin38.ids','m200.ids')
    if not all((root/name).is_file()for name in names):return None
    data={k:(root/k).read_bytes()for k in names}
    D,P=m.res(data['lin38.res'])
    def idx(name):
        L=defaultdict(list)
        for l in data[name].splitlines():
            n,s,i,c,k=map(int,l.split())
            assert i==len(L[n,s])
            L[n,s].append([c,k])
        return L
    S=idx('lin38.ids');M=idx('m200.ids')
    out=dict(sha256={k:hashlib.sha256(v).hexdigest()for k,v in data.items()},groups={})
    for n,s in [(196,14),(195,17),(196,17)]:
        assert len(S[n,s])==len(P[n,s]) and all(c==0 for c,k in S[n,s])
        out['groups'][f'{n},{s}']=dict(S=[k for _,k in S[n,s]],M=M[n,s],T=M[n+1,s],
            prev=columns(1,P,D,n,s-1),H=columns(1,P,D,n,s))
    return out

def swap(J):
    # Labels for the two middle cells of the smash of the two Moore spectra.
    lin=json.loads((HERE/'v17_lin.json').read_text())
    local=lin_certificate()
    if local is not None:assert local==lin
    def block(n,s):
        g=lin['groups'][f'{n},{s}']
        assert len(g['M'])==len(m.Q[n+4,s+1]) and len(g['T'])==len(m.Q[n+5,s+1])
        B=[g['S'].index(k)for c,k in g['M']if c==0]
        T=[g['S'].index(k)for c,k in g['T']if c==1]
        assert len(B)+rank(g['prev'])==len(g['S'])
        assert all((x>>i)&1==0 for x in g['prev']for i in B)
        assert rank([sum(((x>>j)&1)<<k for k,j in enumerate(T))for x in kernel(g['H'])])==len(T)==len(kernel(g['H']))
        return g
    def both(n,s,k):
        g=block(n,s)
        assert g['H'][g['S'].index(k)]==0
        return 1<<g['M'].index([0,k]),1<<g['T'].index([1,k])
    assert both(196,14,410)==(16,32)
    assert both(195,17,383)==(1,16)
    assert both(195,17,386)==(4,128)
    g=block(196,17)
    assert g['M'][:4]==[[0,k]for k in (388,389,390,391)]
    assert not any(g['H'][:4])
    # The chart gives no d3 on beta of the input. All remaining top
    # components of d3 on mask 32 are detected by beta in M(195,17).
    def possible(n,s,x):
        r=J[f'{n},{s}']
        assert r['source_D2_fixed'] and r['target_B2_is_exact']
        row=r['columns_hex'][r['source_cycles'].index(x)]
        tests=[v for v,q in zip(r['quotient_tests'],row,strict=True)if int(q,16)==0]
        return kernel([sum(dot(x,t)<<j for j,t in enumerate(tests))for x in units(r['target_dimension'])])
    assert possible(196,14,16)==[]
    assert possible(197,14,32)==[1,2,4,8,16,128]
    assert not J['196,14']['target_B2_upper']
    assert J['197,14']['target_B2_upper']==[8,4]
    return [16,32]

def stable(z):
    # Check that the secondary coordinates agree with the chart's Moore resolution.
    D,Q=m.res(z.read('work/lower/m200.res'),4)
    for n in range(196,204):
        for s in range(14,21):
            assert Q[n,s]==m.Q[n,s]
            for q in Q[n,s]:
                assert set(t for t in D[q]if t[2]<=8)==set(t for t in m.QD[q]if t[2]<=8)
    J=json.loads(z.read('work/sub60/moore_d3/solution_joint.json'))['rows']
    def cycles(n,s):
        r=J[f'{n},{s}']
        assert r['source_D2_fixed']
        return Solver(r['source_cycles'])
    T=lambda b,t:dot(b,2)^dot(t,3)
    assert all(not T(0,v) for v in M(196,16,1))
    assert kernel(M(196,15,1))==[1,2,4,16]
    for i in (0,1,2,4):
        for j in (0,1):assert no_path(m.QD,200,16,i,(200,18,j))
    # The extension of eta across the mod-two Moore source.
    assert not any(M(197,13,1)) and not any(M(196,14,1))
    assert cycles(195,13).contains(16)
    for d in [1,2]:
        assert dot(3,A.mul(d,3-d))==int(d==1)
    assert [apply(M(195,13,d,t),16)for d,t in [(2,1),(3,3)]]==[8,0]
    assert all(not T(b,t)for b,t in zip(M(194,16,2),M(194,16,3,3),strict=True))
    # nu on the Moore source, with the Cartan cross entry xi1^5.
    assert cycles(193,13).contains(16)
    assert not any(M(193,13,1))
    assert A.base[5][0]==A.base[4][0]+A.base[1][0]==5
    assert [apply(M(193,13,d),16)for d in [4,5]]==[256,0]
    assert all(not T(b,t)for b,t in zip(M(192,16,4),M(192,16,5),strict=True))
    assert all(not T(0,t)for t in M(193,16,4))
    # The eta product of the top lift of 4 can be made a second cycle.
    assert cycles(197,14).contains(4)
    assert apply(M(197,14,2),4)==0
    assert len(m.Q[202,17])==6
    assert all(no_path(m.QD,201,15,2,q)for q in m.Q[202,17])
    assert all(x in [0,1,2,8,16]for x in M(197,15,2))
    assert [dot(16,x)for x in M(196,17,2)]==[1,1,0,0,0,0,0,0]
    assert all(not dot(3,x)for x in J['197,14']['target_B2_upper'])
    return [[8,0],[256,0],[0,4],swap(J)]

def leading():
    # A Moore extension at 14 lifts through 16, excluding the top 16
    # column by v14.py. All its surviving primary images under q vanish.
    D=[2,8,16]
    assert len(m.P[200,14])==len(m.P[201,14])==7
    assert rank(D+[67,56,68])==len(kernel(U(200,14,1)))==6
    assert not any(compose(U(200,14,1),D+[67,56,68]))
    assert not any(compose(U(200,14,2),D))
    assert not any(qcols(200,14)) and not any(qcols(200,14,1,skip=(2,)))
    assert qcols(201,14)==[0,0,0,0,32,0,0]
    assert qcols(200,15)==[0]*7+[8,0]
    assert not any(qcols(200,15,1)) and not any(qcols(201,15))
    for n,d,ids in [(200,0,[1,3,4]),(200,1,[1,3,4]),(201,0,[0,1,2,3,5,6])]:
        for q in m.Q[n+d,15]:
            for i in ids:no_mixed(q,(n,14,i))
    K=[4,10,34]
    for v in (U(200,17,2),qcols(200,17)):assert not any(compose(v,K))
    for i in (1,2,3,5):
        assert no_path(m.PD,200,17,i,(201,19,3))
        for j in (0,1):no_mixed((200,18,j),(200,17,i))
    assert not any(U(201,18,1)) and not apply(M(196,16,1),6)
    assert [dot(x,8)for x in U(200,18,2)]==[dot(x,3)for x in qcols(200,18)]==[0,1,0,0,0]
    return dict(normalized=D,literal_kernel=K,joint_values=[0,0,1],shared_lift=[0,1,0,0,0])

def run(path):
    with ZipFile(path)as src:
        z=Inputs(src)
        m.init(z)
        out=leading()
        out['stable_pairs']=stable(z)
        out.update(secondaries(z))
        out['sha256']=z.used
    return out

if __name__=='__main__':
    print(json.dumps(run(sys.argv[1]if len(sys.argv)>1 else HOME_ZIP),indent=2))
