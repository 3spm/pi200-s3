"""Finite inputs for correcting both Hopf actions on the first degree-201 class.
Run with the full project root as only argument. See corrected201.md.
"""
import sys, io, contextlib, sqlite3, zipfile, os, json
from pathlib import Path
from collections import defaultdict
if not __debug__:raise RuntimeError("Run with assertions")
P=Path(sys.argv[1]).resolve()
L=P/'lower_20261215'; W=P/'work'; D=L/'root/core'
sys.path[:0]=[str(L/'bockstein'),str(L/'geometry'),str(W/'baer')]
from primary import Chart
from ranks import variables
U=Chart(3,65,D/'u')
def dim(n,s):return len(U.row(n,s))
def ordinary(n,lo=0,hi=65):return [s for s in range(lo,hi+1)for _ in U.row(n,s)]
def op(n,s,w):return U.op(n,s,w)
with contextlib.redirect_stdout(io.StringIO()):Q=variables([D/'cmp76.txt'])
zz=zipfile.ZipFile(L/'inputs/kervaire_database.zip')
db=sqlite3.connect(':memory:')
def read(name):db.deserialize(zz.read('kervaire/'+name+'.db'))
def rows(sql):return list(db.execute(sql))
def ss(n,s):return rows(f'select base,diff,level from C2_AdamsE2_ss where t-s={n} and s={s} order by id')
def cmp(n,s):
 a=Q[n,s];h=len(ss(n-4,s-1))
 assert len(a)==h*dim(n,s) and max(a.values())<=1
 return [sum(a[j,i]<<j for j in range(h))for i in range(dim(n,s))]
def cells(n,s):
 return [(c,k)for v in (W/'baer/q198.ids').read_text().splitlines()for m,t,j,c,k in [map(int,v.split())]if (n,s)==(m,t)]
read('C2_AdamsSS_t200')
perm=('0',None,9000)
def arr(n,s,d):
 assert ss(n,s)==[('0','0',10000-d)] and ss(n-1,s+d)==[('0','0',d)],(n,s,d)
def levels(n,s):return sorted(l for x,y,l in ss(n,s))
def factors(n,lo=0):
 a=rows(f'select s,base,diff,level from C2_AdamsE2_ss where t-s={n} and s>={lo} order by s,id')
 return [s for s,b,d,l in a if l>=5000 and d is None]
# Read only the primary and secondary algebra routines in the earlier checker.
src=L/'root/extend/threecells.py'
ctx={'__file__':str(src)}
exec(compile(src.read_text().split('s=(62,12,1);')[0],str(src),'exec'),ctx)
A,bit,DX,up,resolve,eqs=(ctx[k] for k in ['A','bit','DX','up','resolve','equations'])
piv={};proofrows=[]
for k,r in eqs():
 i=len(proofrows);proofrows.append(r)
 val,t=resolve(r,piv)
 if val:
  assert val!=1
  t.add(i);piv[val.bit_length()-1]=val,t
assert len(piv)==15165 and len(proofrows)==28925
def force(v):
 m,t=resolve(v,piv)
 assert m<=1
 for i in t:v^=proofrows[i]
 assert m==v
 return m
def sec(n,s,d=0,i=0,col=0):
 return [sum(force(bit((n+d-1,s+2,j),(n,s,x),i))<<j for j in range(dim(n+d-1,s+2)))for x in range(dim(n,s))]
def clean(x,y,k):
 assert not(set(DX[y])&set(up[x]))
 return force(bit(y,x,k))
assert [clean((43,8,0),(43,10,j),0)for j in (0,1)]==[0,0]
assert [clean((70,13,0),(71,15,j),0)for j in (0,1)]==[0,1]
assert clean((64,13,0),(71,15,0),0)==0
assert clean((60,13,0),(71,15,0),4)==0
assert clean((60,13,0),(63,15,0),0)==0
assert A.code(ctx['parse']([0,4]))==16
ctx['test_coaction'](12,16,4,8)
assert DX[71,15,0].get((60,14,0),0)&16==0
assert DX[71,15,0].get((63,14,0),0)&1==0
assert DX[63,14,0].get((60,13,0),0)==0
assert DX[63,15,0].get((60,14,0),0)&1==0
assert not dim(71,14) and not dim(70,15)
# The needed low lines of the ordinary tower.
assert ordinary(43)==[8,10,10,13,16,18,19]
assert ordinary(44)==[10,11,12,15,18,19,20,21]
assert ordinary(42,10)==[11,14,17] and op(43,8,1)==[0]
arr(40,11,4);arr(40,14,3);arr(39,12,4)
assert cmp(44,12)==[1] and cmp(44,15)==[1]
assert factors(39,10)==[18]
assert ordinary(56,11)==[12,13,15,18,21,28]
assert cmp(56,12)==[1] and ss(52,11)==[perm]
assert cmp(57,9)==[1] and ss(53,8)==[perm] and sec(57,9)==[0]
assert sec(58,7)==[0] and cmp(58,7)==[1] and cmp(57,10)==[1]
arr(54,6,3);arr(53,14,3)
assert op(57,9,4)==[1] and op(60,10,4)==[1,0]
assert cmp(63,11)==[0,1] and ss(59,10)==[perm]
assert factors(58)==[9,10,28,29,30] and factors(59)==[8,10,13,29,30]
assert ordinary(63,10,14)==[11,11,12,14]
assert op(57,9,8)==[1] and op(61,9,4)==[2,0] and op(61,10,4)==[1]
assert ordinary(64,10,14)==[10,10,11,12,13,14]
assert op(58,8,4)==[1] and sec(58,8)==[0] and cmp(58,8)==[1]
assert ss(54,7)==[perm] and cmp(57,11)==[0,1] and ss(53,10)==[perm]
assert op(57,11,4)==[0,1]
assert sec(61,9)==[0,0] and sec(61,10)==[0] and cmp(61,9)==[0,1]
assert cmp(61,10)==cmp(60,13)==cmp(60,14)==[1]
arr(57,9,3);arr(57,8,5)
assert sec(64,13)==[0]
assert sec(65,10)==[1,0,0] and op(64,13,8)==op(64,14,8)==[0]
assert op(63,14,8)==[0]
# b and the degree-71 corrections.
assert ordinary(70,0,20)==[10,13,16,16,17,19,20]
assert sec(71,8)==[1] and sec(70,13)==[0] and cmp(70,13)==[4]
assert cells(66,12)[2][0]==1 and levels(66,12)==[3,9000,9000]
assert sec(70,16)==[0,2] and cmp(70,16)==[1,2]
assert levels(66,15)==[9000,9998]
assert op(70,13,2)==[0] and op(70,13,4)==[0] and not dim(73,15)
assert ordinary(69,15,21)==[15,17,18,18,20,21]
assert levels(65,16)==[9996] and levels(65,17)==[2,9996] and levels(65,20)==[9998]
arr(66,16,3)
assert ordinary(71,0,16)==[8,9,10,11,12,15,15,16]
assert sec(72,9)==[0,1] and sec(71,9)==sec(71,10)==sec(71,12)==[0]
assert op(71,12,4)==[1]
assert cmp(71,16)==[1] and ss(67,15)==[perm] and cells(67,15)[0][0]==1
assert factors(67,16)==[33,34]
# Degree 74, two low comparisons just below the general stable range.
assert ordinary(74,13)==[13,14,15,15,16,18,18,19,20,21,22,24,25,27,30,33]
assert factors(70,17)==[]
assert sec(75,14)==[0] and sec(75,15)==[0]
assert cmp(75,14)==[4] and cmp(75,15)==[2]
assert cells(71,13)==[(0,33),(0,34),(0,35)]
assert cells(72,13)==[(0,36),(1,33)]
assert cells(71,14)==[(1,29),(1,31)]
assert cells(70,14)==[(0,29),(0,30),(0,31)]
assert len(cells(74,14))==1
def action(n,s,w):
 labels=[];h=[0]*len(cells(n,s))
 with (W/'baer/q198.res').open()as f:
  next(f)
  for r in f:
   m,t,j,c,*data=map(int,r.split())
   if (m,t)==(n+w-1,s+1):
    for i,v in zip(data[::2],data[1::2]):
     a,b,k=labels[i]
     if (a,b)==(n,s) and v&1:h[k]^=1<<j
   labels.append((m,t,j))
 return h
assert action(69,13,2)==[4,0] and action(71,13,4)[2]==0
def mb(n,s):
 return rows(f'select mon from C2_AdamsE2_basis where t-s={n} and s={s} order by id')
assert mb(71,13)==[('127,1,0',),('126,1,0',),('13,2,24,1,0',)]
assert mb(71,14)==[('23,1,27',),('119,1,1',)]
assert rows('select id,cell,cell_coeff from C2_AdamsE2_generators where id in (1,27) order by id')==[(1,1,'1,1'),(27,1,'13,2')]
assert ('1','1',9997)in ss(71,14) and ('0','0',9996)in ss(71,13)
assert levels(70,17)==[3,4] and levels(70,18)==[9997]
assert cmp(75,17)==[1,2] and levels(71,16)==[9996,9997] and sec(75,17)==[0,0]
assert levels(71,17)==[9996]
assert levels(70,19)==[3] and levels(70,20)==[4] and levels(70,21)==[4]
assert mb(74,14)==[('2,1,126,1,0',)]
# Stable sphere and cone checks.
read('S0_AdamsSS_t261')
def sb(n,s):return [a for a, in rows(f'select mon from S0_AdamsE2_basis where t-s={n} and s={s} order by id')]
def sf(n,lo):return [a for a, in rows(f'select s from S0_AdamsE2_ss where t-s={n} and s>={lo} and diff is null and level>=5000 order by s')]
assert sb(69,13)==['119,1']
assert sb(71,13)==['127,1','126,1','13,2,24,1']
assert sb(71,14)==['0,1,127,1','0,1,126,1']
assert sb(74,14)==['2,1,126,1','0,1,8,1,80,1']
assert {'2,1,13,1,24,1','2,1,127,1;0,1,8,1,80,1'}<={r for r, in rows('select rel from S0_AdamsE2_relations')}
assert sf(51,8)==[8,9,25,26,27] and sf(52,25)==[]
assert sb(51,8)==['2,1,53,1'] and sb(51,9)==['13,1,24,1']
assert sb(66,15)==['8,1,9,1,32,1']
read('Ceta_AdamsSS_t200')
assert rows('select id,cell,cell_coeff from Ceta_AdamsE2_generators where id in (2,15) order by id')==[(2,2,'2,1'),(15,2,'24,1')]
for s,m in [(8,'53,1,2'),(9,'13,1,15')]:
 assert rows(f'select mon from Ceta_AdamsE2_basis where t-s=53 and s={s} order by id')[0]==(m,)
 assert ('0',None,9000)in rows(f'select base,diff,level from Ceta_AdamsE2_ss where t-s=53 and s={s}')
read('cofseq_S0__C2__S0')
def co(c,n,s):return rows(f'select base,diff,level from cofseq_S0__C2__S0 where iC={c} and t-s={n} and s={s}')
assert ('0','0',10000)in co(1,67,15) and ('0','1',10000)in co(0,66,15)
# Independently lift the two stable primary products.
import tempfile,subprocess
with tempfile.TemporaryDirectory() as d:
 exe=Path(d)/'prod'; out=Path(d)/'pair'
 subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O2','-I'+str(W/'src'),str(L/'bockstein/prod_low.cpp'),'-o',str(exe)],check=True)
 subprocess.run([str(exe),str(D/'u'),str(out),'20','4','13','12','43','71'],input='43 56\n',text=True,capture_output=True,check=True)
 v=[tuple(map(int,s.split()))for s in out.with_suffix('.prod').read_text().splitlines()]
 assert [r for r in v if r[:5]==(43,8,0,20,4)]==[(43,8,0,20,4,0,0)]
 assert [r for r in v if r[:5]==(56,9,0,14,4)]==[(56,9,0,14,4,0,0)]
 dims=out.with_suffix('.dims').read_text().splitlines()
 assert '4 20 1' in dims and '4 14 1' in dims
print('All correction checks passed, including the two clean top-cell tests and the degree-74 d3 and d4 identifications.')
