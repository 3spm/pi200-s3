"""Signed primary-to-secondary R comparison for the 201,16 unit 2.

Same mixed relation as bockstein_20261214/R_secondary.md. Use the supplied
primary R export and selected triangular secondary rows. Standard Python.
"""
from functools import cache,lru_cache
from collections import defaultdict
from pathlib import Path
import sys,gzip,json,hashlib
if not __debug__:raise SystemExit('Assertions required')
HERE=Path(__file__).resolve().parent
BASE=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else next(
 p for d in (HERE,*HERE.parents) for p in (d,d/'source')
 if (p/'batch_20261215/transfer/plane16check.py').is_file())
sys.path.append(str(HERE.parent/'jointcounts'))
from delta_milnor import Algebra
RC=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else BASE/'bockstein_20261214/left/r16.txt.c.gz'
BASE=BASE/'bockstein_20261214'
w,f,wid,low,high,smin,smax=-1,0,6,190,203,16,20
A=Algebra(10)
assert hashlib.sha256((BASE/'left/full21.res').read_bytes()).hexdigest()=='c7ce21502af83485a1acb22c830100cb482dc87b7024e66a0f31c0c75bfd33e5'
def xor(It):
 out=set()
 for row in It: out.symmetric_difference_update(row)
 return out
def bits(x):
 while x:
  b=x&-x; yield b.bit_length()-1; x^=b

def resolution(shift,adams):
 R=defaultdict(list);d={};gens=[]
 with (BASE/'left/full21.res').open() as fi:
  next(fi)
  for line in fi:
   n,s,i,k,*r=map(int,line.split())
   q=n-shift,s-adams,i
   gens.append(q)
   if not (low-wid<=q[0]<=high+1 and smin-2<=q[1]<=smax):continue
   R[q[:2]].append(q)
   D=[]
   for j,val in zip(r[::2],r[1::2]):
    p=gens[j];deg=q[0]+1-p[0]
    if deg<=wid+1:D.extend((p,A.base[deg][o],deg)for o in bits(val))
   d[q]=D
 return d,R
PD,P=resolution(0,0)
QD,Q=resolution(w,f)

data=json.loads(gzip.decompress(RC.read_bytes()))
assert data['window']==[8,172,10,27] and data['free']==5108
C={(d,m,s,i,j,a):frozenset(x)for d,m,s,i,j,a,x in data['data']
   if d<=wid and low-wid<=m<=high+1 and smin-2<=s<=smax}
unknown={};missing=600000;envelope=1<<20;HBASE=1<<40;U={}
def mon(a,b):
 if not a or a==b:return b
 if not b:return a
 if a>b:a,b=b,a
 return (a<<20)+b
def prod(x,y):
 if not x or not y:return ()
 if x=={0}:return y
 if y=={0}:return x
 out=set()
 for a in x:
  for b in y:
   u=mon(a,b)
   if u in out:out.remove(u)
   else:out.add(u)
 return out

def get(src,key):
 global missing
 if key not in src:
  missing+=1
  assert missing<envelope
  src[key]=frozenset([missing])
  unknown[missing]=key
 return src[key]
def v(kind,g,z,a=0):
 e=g[0]+1-z[0];assert g[1]==z[1]+2 and 0<=e<=8
 if kind=='u':return get(U,(e,*z,g[2],a))
 return get(U,(e,z[0]+w,z[1]+f,z[2],g[2],a))
def c(q,p,a=0):
 d=q[0]-p[0];assert q[1]==p[1] and 0<=d<=8
 assert p[1]>=9 and q[0]>=170 and q[1]<=42 and d<=wid
 return C.get((d,*p,q[2],a),frozenset())
def h(q,p,a=0):
 d=q[0]-p[0];assert q[1]==p[1]+1 and 0<=d<=8
 t=HBASE+(d<<32)+(p[0]<<24)+(p[1]<<18)+(p[2]<<12)+(q[2]<<6)+a
 assert max(p[1],p[2],q[2],a)<64
 return t
@lru_cache(10000)
def cs(q,n):
 return [(p,A.base[d][op],d,t)for d in range(n+1)for p in P[q[0]-d,q[1]]for op in range(len(A.base[d]))if (t:=c(q,p,op))]
def relation(q,z):
 deg=q[0]+1-z[0];paths=[]
 for p,a,d in QD[q]:
  if d<=deg:
   for i,b in enumerate(A.base[deg-d]):
    if (t:=c(p,z,i)):paths.append((a,b,t,1))
 for p,a,d,t in cs(q,deg-1):
  for zz,b,e in PD[p]:
   if zz==z:paths.append((a,b,t,-1))
 lo=[set()for _ in A.base[deg]];hi=[set()for _ in lo];Y=defaultdict(set)
 for a,b,t,sgn in paths:
  assert A.deg[a]+A.deg[b]==deg
  for i in bits(A.mul(a,b)):
   hi[i].symmetric_difference_update(prod(lo[i],t))
   if sgn<0:hi[i].symmetric_difference_update(t)
   lo[i].symmetric_difference_update(t)
  for i in bits(A.two.get((a,b),0)):hi[i].symmetric_difference_update(t)
  for u,V in A.ycomponent(a,b):
   for i in bits(V):Y[u,i].symmetric_difference_update(t)
 assert not any(lo),(q,z,deg,lo)
 for i,t in enumerate(hi):Y[-1,i]=t
 return [(u,A.base[deg-A.corr_deg(u)][i],t)for(u,i),t in Y.items()if t]
relation=lru_cache(3000)(relation)
@lru_cache(5000)
def sq(p,z):
 deg=p[0]+2-z[0];paths=[]
 for u,a,d in PD[p]:
  if d<deg:
   paths.extend((a,b)for zz,b,e in PD[u] if zz==z)
 return A.secprod(paths,deg)
@lru_cache(None)
def action(a,u,w):return A.obstruction(a,[(u,w)])
def mixed(q,z):
 g=q[0]+1-z[0]
 rows=[set() for _ in A.base[g]]
 def add(mask,poly):
  for i in bits(mask):rows[i].symmetric_difference_update(poly)
 for e in range(g):
  for p in P[q[0]-e,q[1]-1]:
   for zz,b,d in PD[p]:
    if zz==z:
     for i,a in enumerate(A.base[e]):add(A.mul(a,b),(h(q,p,i),))
 for p,a,d in QD[q]:
  if d<=g:
   for j,b in enumerate(A.base[g-d]):add(A.mul(a,b),(h(p,z,j),))
  if d<=g:
   for u,w,t in relation(p,z):
    add(action(a,u,w),t)
 for e in range(g+1):
  for p in Q[q[0]+1-e,q[1]-2]:
   for j,b in enumerate(A.base[g-e]):
    if (t:=c(p,z,j)):
     for i,a in enumerate(A.base[e]):
      if (m:=A.mul(a,b)):add(m,prod(t,v('m',q,p,i)))
 for p,a,d,t in cs(q,g):
  for j,b in enumerate(A.base[g-d]):
   if (m:=A.mul(a,b)):add(m,prod(t,v('u',p,z,j)))
  if d:add(A.obstruction(a,sq(p,z)),t)
 return rows

def coord(q):
    if not q:return ()
    ((m,t,j,*op),(n,s,i))=q
    assert s+2==t
    return m+1-n,n,s,i,j,op[0]if op else 0

def raw(A):
    return xor([ (coord(q),)for q in A])
def reduce(maps,rows):
    @cache
    def norm(v):
        if v not in rows:return frozenset((v,))
        return frozenset(xor(norm(u)for u in raw(rows[v])if u!=v))
    return [xor(norm(v)for v in m)for m in maps]


# Each selected signed row is indexed by output, input and dual Milnor slot.
# Output coordinates are shifted by one stem as in the project mixed relation.
tests=[[[201, 16, 2, 4], [[[196, 19, 2], [191, 17, 3], 2], [[196, 19, 2], [194, 17, 4], 1], [[197, 18, 5], [195, 16, 2], 1], [[199, 19, 1], [194, 17, 4], 2], [[199, 19, 1], [197, 17, 0], 1], [[199, 19, 4], [194, 17, 4], 2], [[199, 19, 4], [197, 17, 5], 1], [[200, 18, 5], [195, 16, 2], 2], [[200, 18, 5], [198, 16, 0], 1], [[201, 19, 3], [197, 17, 5], 0], [[202, 19, 0], [197, 17, 0], 1], [[202, 19, 0], [197, 17, 5], 1], [[202, 19, 0], [197, 17, 5], 2], [[202, 19, 0], [198, 17, 0], 0], [[202, 19, 0], [200, 17, 0], 0], [[202, 19, 0], [200, 17, 0], 1], [[202, 19, 1], [197, 17, 5], 0], [[202, 19, 1], [197, 17, 5], 2], [[202, 19, 1], [200, 17, 0], 0], [[202, 19, 1], [200, 17, 0], 1], [[202, 19, 2], [197, 17, 5], 0], [[202, 19, 4], [197, 17, 5], 0], [[203, 18, 0], [198, 16, 0], 2], [[203, 18, 0], [198, 16, 8], 2], [[203, 18, 0], [201, 16, 1], 1], [[203, 18, 0], [201, 16, 3], 1], [[203, 18, 3], [198, 16, 0], 2], [[203, 18, 3], [198, 16, 8], 0], [[203, 18, 3], [201, 16, 1], 0], [[203, 18, 3], [201, 16, 1], 1], [[203, 18, 4], [198, 16, 0], 2], [[203, 18, 4], [198, 16, 8], 0], [[203, 18, 4], [201, 16, 1], 1], [[203, 19, 3], [199, 17, 0], 0], [[203, 19, 3], [199, 17, 0], 1], [[203, 19, 3], [199, 17, 1], 0], [[203, 19, 3], [199, 17, 1], 1], [[203, 19, 3], [200, 17, 0], 0], [[203, 19, 3], [200, 17, 0], 1], [[203, 19, 3], [200, 17, 1], 1], [[203, 19, 3], [200, 17, 2], 1], [[203, 19, 3], [200, 17, 4], 1], [[203, 19, 3], [201, 17, 1], 1]]], [[201, 16, 2, 80], [[[202, 18, 6], [201, 16, 1], 0]]]]
def verify():
 assert [tag for tag,r in tests]==[[201,16,2,4],[201,16,2,80]]
 maps=[]
 for (n,s,x,test),rr in tests:
  assert len(rr)==(43 if test==4 else 1)
  src=(201,16,1)
  assert not any(c(q,src)for q in Q[201,16])
  assert not any(src==p and d==1 for q in P[201,17]for p,a,d in PD[q])
  assert not any(xor(c((201,17,j),p)for j in bits(test))for p in P[201,17])
  terms={h((n,s+1,j),src)for j in bits(test)}
  for q,z,i in rr:
   q,z=tuple(q),tuple(z)
   assert q in Q[q[:2]] and z in P[z[:2]]
   assert z[1]+2==q[1] and 0<=q[0]+1-z[0]<=wid
   terms.symmetric_difference_update(mixed(q,z)[i])
  coeff=defaultdict(set)
  for a in terms:
   assert a<HBASE
   i=a>>20;j=a&(envelope-1)
   if j in unknown:
    assert i<20000
    coeff[i].add(unknown[j])
   else:
    assert j<20000 and i<20000
    coeff[i or j].add(())
  maps.extend(coeff.values())
 rawdata=(HERE/'r17raw.json.gz').read_bytes()
 assert hashlib.sha256(rawdata).hexdigest()=='31b5207eef5efc4c2c9c6f0fea0050fe519fe3a7d1ce64e6c5f22ebf0a366af6'
 rows={coord(row[-1]):row for row in json.loads(gzip.decompress(rawdata))}
 assert len(rows)==15225 and len(maps)==163 and not any(reduce(maps,rows))
 print('PASS 44 signed mixed rows and 15,225 selected secondary rows, tests 4 and 80')
if __name__=='__main__':verify()
