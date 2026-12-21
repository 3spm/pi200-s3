"""Recompute the primary James–Hopf coefficients and the cone and differential tests."""
from pathlib import Path
import os,sys,subprocess,tempfile,json
from functools import cache
here=Path(__file__).resolve().parent
degree=here.parent
base=degree.parent/'low'
source=degree.parents[1]/'source'
sys.path[:0]=[str(base),str(degree),str(source/'work/baer')]
from write import Algebra,Res,extract,export
from cr import crop
from cone import C
import linmod as L
from ranks import variables
if not __debug__:raise RuntimeError('Assertions required')
D={};Data={}
def call(cwd,cmd,env={},stdout=None,input=None):
    subprocess.run([str(x)for x in cmd],cwd=cwd,env={**os.environ,**env},stdout=stdout,input=input,check=True,text=True,stderr=log)
def chart(n,limit,h):
    p=temp/f'b{n}';p.mkdir()
    with open(p/'dims','w')as f:call(p,[temp/'susp',n+limit,h,1,0],{'B':str(n)},f)
    for l in (p/'dims').read_text().splitlines():
        s,t,d,*_=map(int,l.split());D[n,t-n-s,s]=d
def d(n,r,s):return D[n,r,s]
def primary(n,r,s,t):
    p=temp/f'b{n}'
    src=[int(l.split()[2])for l in (p/f'sq{s}.txt').read_text().splitlines()if int(l.split()[1])==n+r+s]
    tgt=[l.split()[3:]for l in (p/f'sq{s+1}.txt').read_text().splitlines()if int(l.split()[1])==n+r+s+t]
    assert (len(src),len(tgt))==(d(n,r,s),d(n,r+t-1,s+1))
    return [sum((f'{i}/{t}'in row)<<j for j,row in enumerate(tgt))for i in src]
def comparison(n,m,limit,h,delta=None,shift=0,component=0):
    if delta is None:delta=m-n
    p=temp/f'c{n}_{m}_{delta}_{shift}';p.mkdir()
    with open(p/'dims','w')as f:
        call(p,[temp/'suspend',n+limit,h,1,0],{'BOTTOM':str(n)},f,f'q {m} {delta} {shift} {component} ../b{m}\n')
    for l in (p/'dims').read_text().splitlines():
        s,t,z,*_=map(int,l.split())
        if s and n+s<=t<=n+s+limit:assert D[n,t-n-s,s]==z
    rows=[tuple(map(int,l.split()))for l in (p/'q').read_text().splitlines()]
    def get(r,s):
        a=[0]*d(n,r,s)
        for t,u,i,j in rows:
            if t==n+r and u==s:
                assert j<d(m,n+r+delta-m,s+shift)
                a[i]^=1<<j
        return a
    return get
def second(n):
    p=temp/f'b{n}'
    t=Res(Algebra(28),1,13,35,n+78).unstable(p)
    extract(t,p/'c.res')
    call(p,[temp/'batch',base/'power28.alg','c.res','d.json',28,3,6,0,40,13,0],stdout=log)
    piv={}
    def variable(v):
        if not v:return ()
        ((w,u,i),(m,s,j))=v
        assert u==s+2 and w==m-1
        return m-n,s,j,i
    for row in json.load(open(p/'d.json')):
        variables=[variable(z)for z in row]
        assert variables[-1]and variables[-1]not in piv
        piv[variables[-1]]=variables[:-1]
    @cache
    def reduce(v):
        if v not in piv:return frozenset([v])
        a=frozenset()
        for z in piv[v]:a=a.symmetric_difference(reduce(z))
        return a
    def read(r,s):
        result=[]
        for i in range(d(n,r,s)):
            line=0
            for j in range(d(n,r-1,s+2)):
                x=reduce((r,s,i,j));assert x<=frozenset([()]),(n,r,s,i,j,x)
                line|=int(bool(x))<<j
            result.append(line)
        return result
    return read

def run():
    for src in ('susp','suspend','batch','hopf','sec','cgen','compare'):
        path=(base/(src+'.cpp')if src in ('susp','suspend','batch')else here/'hopf.cc' if src=='hopf' else degree/(src+('.cpp' if src=='sec' else '.cc')))
        call(temp,[os.environ.get('CXX','c++'),'-std=c++20','-O2','-I',degree,path,'-o',temp/src])
    alg=Algebra(28)
    power=base/'power28.alg'
    chart(3,85,25)
    chart(5,78,17)
    for n in (6,7,9,77):chart(n,78,13)
    extract(Res(alg,1,25,4,88).unstable(temp/'b3'),'y.res')
    extract(Res(alg,1,17,4,80).unstable(temp/'b5'),'hs5.res')
    call(temp,[temp/'hopf',power,'y.res','hs5.res',79,15,18,4,1,18,'h.txt'],stdout=log)
    call(temp,[temp/'compare',power,'y.res',source/'work/baer/q198.res',88,25,18,4,1,18,'q.txt'],stdout=log)
    H=variables(['h.txt'])
    Q=variables(['q.txt'])
    def checkmap(table,n,s,r,m):
        assert len(m)==d(3,n-3,s)
        assert table[n,s]=={(j,i):(x>>j)&1 for i,x in enumerate(m)for j in range(r)}
    checkmap(H,6,2,1,[1])
    assert d(5,71,8)==4 and d(5,72,12)==2
    checkmap(H,76,9,4,[2,4])
    checkmap(H,77,13,2,[3])
    print('PASS. The two primary James–Hopf matrices are forced.')
    checkmap(Q,76,11,2,[0,1])
    tags=[int(l.split()[3]) for l in (source/'work/baer/q198.ids').read_text().splitlines()if tuple(map(int,l.split()[:2]))==(72,10)]
    assert tags==[0,1] and [x.endswith(',0')for x in L.basis(L.M,72,10)]==[False,True]
    L.survives(L.M,72,10,'1')
    assert primary(3,73,11,2)==[0,2] and primary(3,74,12,4)==[1,0]
    assert d(3,77,13)==1 and d(3,78,10)==1 and all(d(3,78,s)==0 for s in range(10))
    c={n:second(n) for n in (3,5,6,7,9)}
    assert c[3](78,11)==[0] and c[3](73,11)==[0,0]
    print('PASS. The filtration-12 correction has the required coefficients.')
    export(Algebra(18),'pow18')
    for k in (1,2):
        p='hs5_'+str(k)
        call(temp,[temp/'cgen',power,'hs5.res',k,80,16,p],stdout=log)
        crop(p+'.res',p+'_18.res',18,2,16,35,80)
        call(temp,[temp/'sec','pow18.alg',p+'_18.res',p+'.json'],stdout=log)
    Emap={(n,m):comparison(n,m,74,13)for n,m in [(5,6),(5,9),(5,77),(7,9)]}
    def E(n,m,r,s):return Emap[n,m](r,s)
    def zero(n,r,s):assert not any(c[n](r,s)),(n,r,s,c[n](r,s))
    act=primary
    # Incoming d3 and d2 in U5(72,11)
    assert d(5,72,11)==2
    assert [d(5,73,s)for s in range(10)]==[0]*7+[1,3,3]
    for s in (7,8,9):zero(5,73,s)
    assert E(5,6,73,8)==[4,0,0] and E(5,6,72,11)==[2,4]
    zero(6,73,9)
    assert act(6,66,7,8)[0]==4 and c[6](66,7)[0]==0
    assert act(6,65,10,8)==[0]
    # Bottom symbol and its Moore lift
    assert d(5,58,6)==1 and act(5,58,6,1)==[0]
    zero(5,58,6)
    P=C('hs5_1','hs5.res',1)
    assert P.ids[64,6]==[(0,0),(0,1),(1,0)]
    assert P.ids[63,8]==[(0,0),(0,1),(1,0),(1,1)]
    assert P.col(64,6,2)==[]
    assert E(5,6,58,6)==[0] and E(5,6,57,9)==[24,12]
    assert c[6](58,7)==[16,0,16]
    zero(5,58,7)
    assert d(5,58,9)==0
    # The 4th differential on this Moore class has bottom in <3>
    assert E(5,9,58,6)==[0] and E(5,9,57,10)==[2,2]
    zero(9,58,8)
    assert d(9,58,7)==1
    assert act(7,51,6,8)==[1] and E(7,9,58,7)[0]==1
    assert d(7,50,8)==d(7,50,9)==0
    # Precompose with the coextension of sigma squared
    assert act(5,58,6,16)==[1] and act(5,57,10,16)==[2,2]
    print('Both bits in U5(72,11) have no incoming differential.')

    assert E(5,77,72,12)==[1,0] and E(5,77,73,7)==[0]
    assert L.ss(L.S,72,st='s=12')==[(12,'0',None,9000)]
    assert L.ss(L.S,73,st='s<=10')==[(7,'2',None,9000),(7,'1',None,9000),(7,'0',None,9995),(8,'0',None,9000),(9,'0','0',3)]
    print('PASS. No unstable incoming to U5(72,12) has nonzero stable component.')
    assert c[5](68,7)==[1] and act(5,60,8,8)==[0,1] and act(5,68,7,4)==[4]
    assert act(5,53,7,8)==[1,2] and act(5,52,10,8)==[0,0]
    zero(5,53,7)
    zero(5,60,8)
    assert d(5,67,10)==0 and act(5,67,11,4)==[4]
    assert act(5,68,8,4)==[8,4]
    zero(5,68,8)
    assert act(5,57,7,8)==[1,2] and act(5,64,8,8)==[1,0]
    zero(5,57,7)
    assert E(5,6,57,7)==[8,8] and E(5,6,56,10)==[2,4]
    zero(6,57,8)
    print('PASS. The C-sigma composite, nu adjustments and sigma-square correction.')
    A=C('hs5_2','hs5.res',2)
    assert A.ids[78,9]==[(0,0),(0,1),(1,0),(1,1),(1,2),(1,3)]
    assert A.ids[77,11]==[(0,0),(1,0)]
    assert [A.col(78,9,i) for i in range(6)]==[[],[],[],[((0,0),{()})],[],[]]
    assert A.ids[78,10]==[(0,0),(0,1),(1,0),(1,2)]
    assert A.ids[77,12]==[(0,0),(1,0),(1,1),(1,2)]
    assert all(not any(tag[0]==0 for tag,_ in A.col(78,10,i)) for i in range(4))
    assert act(5,71,9,2)==[0,0,0,0] and act(5,71,10,2)==[0,2,0] and act(5,71,11,2)==[0,2]
    zero(5,71,9)
    zero(5,71,10)
    print('PASS. Both C-eta tests and the full ordinary d2 vanishings.')
with tempfile.TemporaryDirectory() as name:
    prev=Path.cwd()
    temp=Path(name)
    with (temp/'compiler.log').open('w')as log:
        try:
            os.chdir(temp)
            run()
        except Exception:
            log.flush()
            print((temp/'compiler.log').read_text()[-1000:],file=sys.stderr);raise
        finally:os.chdir(prev)
