"""Recompute the incoming test in relative stem 62 and the low composition.
No downloaded binaries. Python 3.11 and a C++20 compiler are sufficient.
"""
from pathlib import Path
import os,sys,subprocess,tempfile,json
from functools import cache
from write import Algebra,Res,extract,export
base=Path(__file__).resolve().parent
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
    for src in ('susp','suspend','batch'):
        call(temp,[os.environ.get('CXX','c++'),'-std=c++20','-O3',base/(src+'.cpp'),'-o',temp/src])
    if '--algebra' in sys.argv:
        export(Algebra(28),str(temp/'test'))
        assert (temp/'test.alg').read_bytes()==(base/'power28.alg').read_bytes()
    for n in (5,6,7,9):chart(n,78,13)
    chart(3,28,5);chart(29,39,6);chart(52,49,10)
    a,b,c,g=[second(n)for n in (5,6,7,9)]
    assert b(48,7)==[0]and b(47,10)==[2,2,0]
    assert c(48,7)==[0]and c(48,8)==[0]
    e=comparison(6,7,49,10)
    assert e(48,7)==[1]and e(47,10)==[1,2,0]
    stable=comparison(7,52,49,10)
    assert d(52,47,10)==1 and stable(47,10)==[0,1]
    print('PASS. The two comparisons give the single possible target 3, detected stably.')
    assert primary(7,48,7,16)==[2]
    assert primary(7,48,7,8)==[4]
    assert primary(7,55,8,8)[2]==4
    assert primary(7,61,8,2)[0]==4
    assert primary(7,63,7,1)==[0,0]
    assert primary(7,62,10,1)==[4,0]
    assert all(not any(c(r,s))for r,s in [(61,8),(63,8),(63,9)])
    print('PASS. Moore correction limits the h4 product to 4.')
    e=comparison(5,7,64,11)
    assert a(63,7)==[0,10] and e(63,7)==[0,2]
    assert a(63,8)==[0]*4 and e(63,8)==[1,0,2,0]
    assert a(63,9)==[0] and e(62,11)==[4,2]
    assert not any(d(5,63,s)for s in range(1,7))
    assert a(56,7)==[0,0,4] and g(56,8)==[0,0]
    j=comparison(5,9,57,10)
    assert j(56,7)==[12,12,8] and j(55,10)==[0,3,4]
    assert primary(5,56,7,8)==[1,10,8] and primary(5,55,10,8)==[0,2,0]
    print('PASS. No earlier boundary at (62,11) for S5 has bit 2.')
    assert not any(d(29,36,s)for s in range(1,4))
    assert primary(29,36,4,2)==[0] and d(29,37,6)==2
    assert comparison(3,5,25,5)(25,5)==[2]
    k=comparison(29,5,38,6,1,5,1)
    assert k(0,0)==[2] and k(37,6)==[0,0]
    print('PASS. The suspended square term gives zero on both primary coordinates.')
with tempfile.TemporaryDirectory()as t:
    temp=Path(t)
    with (temp/'compiler.log').open('w')as log:
        try:run()
        except Exception:
            log.flush()
            print((temp/'compiler.log').read_text()[-1000:],file=sys.stderr);raise
