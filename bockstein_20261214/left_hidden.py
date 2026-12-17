"""Hidden left composition on a suspended right factor using the signed mixed relation."""
import sys,json,time,pickle,resource,gzip
from functools import cache,lru_cache
from collections import Counter,defaultdict
from inputs import ROOT,BASE,CERT
from family import promoted,chart_rows
from binary import Solver,apply,kernel,basis,annihilator,rows
sys.path.insert(0,str(ROOT/'work/secondary'))
from milnor import Algebra
A=Algebra(10)
start=time.monotonic()
def rep(*a): print(*a,'t',round(time.monotonic()-start,2),'memMB',int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6),flush=True)

def xor(It):
 out=set()
 for row in It: out.symmetric_difference_update(row)
 return out
def bits(x):
 while x:
  b=x&-x; yield b.bit_length()-1; x^=b

tag,w,f,wid,low,high,smin,smax=sys.argv[1:9]
w,f,wid,low,high,smin,smax=map(int,(w,f,wid,low,high,smin,smax))
assert high+w+1<=204 and smax+f<=46 and smin>=11 and low-wid>=170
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
def projected():
 C=defaultdict(frozenset)
 packed=BASE/'left'/(tag+'.txt.c.gz')
 if packed.exists():
  data=json.loads(gzip.decompress(packed.read_bytes()))
  ws,nlo,flo,fhi=data['window']
  assert ws>=wid and nlo<=low-wid and flo<=smin-2 and smax<=fhi
  assert data['free']<20000
  for d,m,s,i,j,a,x in data['data']:
   if d<=wid and low-wid<=m<=high+1 and smin-2<=s<=smax:
    C[d,m,s,i,j,a]=frozenset(x)
  rep('C terms',len(C),data['free'],sum(map(len,C.values())))
  return C
 idx={0:0}
 with (BASE/'left'/(tag+'.txt.proj')).open() as fi:
  for line in fi:
   degree,m,s,i,j,a,rs=line.split(' ',6)
   d,m,s,i,j,a=map(int,(degree,m,s,i,j,a))
   if d>wid or m<low-wid or m>high+1 or s<smin-2 or s>smax:continue
   C[d,m,s,i,j,a]=frozenset(idx.setdefault(int(v),len(idx)) for v in rs.split())
 rep('C terms',len(C),len(idx),sum(map(len,C.values())))
 assert len(idx)<20000
 return C
C=projected()
cf={};unknown={};missing=600000
envelope=1<<20;HBASE=1<<40
def secondaries():
 src=CERT/'left_secondary.json.gz'
 if not src.is_file():
  su,uf=pickle.load(open(BASE/'mixed_agent/u.pkl','rb'))
  data=[[d,n,s,i,j,o,sorted(v)] for (d,n,s,i,j,o),v in su.items() if n>=166 and s>=9 and d<=8]
  src.write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
  del su,uf
 else:data=json.loads(gzip.decompress(src.read_bytes()))
 return {(d,n,s,i,j,o):frozenset(v) for d,n,s,i,j,o,v in data if low-wid<=n<=high+w+1 and d<=wid and smin-2<=s<=smax+f}
U=secondaries()
M=U;mf=uf={}
rep('secondary',len(U))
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
 t=src.get(key)
 if t is None:
  tag='u' if src is U else 'm' if src is M else 'c'
  missing+=1;assert missing<envelope
  t=src[key]=frozenset([missing]);unknown[missing]=(tag,key)
  assert src is not C,(src is C,key)
 return t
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
def name(t):
 if t>=HBASE:
  v=t-HBASE
  return 'H',v>>32,(v>>24)&255,(v>>18)&63,(v>>12)&63,(v>>6)&63,v&63
 if t>=envelope:return name(t>>20),name(t&(envelope-1))
 if not t:return '1'
 if t<100:return 'q',t
 if t in cf:return 'c',cf[t]
 if t in uf:return 'u',uf[t]
 if t in mf:return 'm',mf[t]
 if t in unknown:return 'free',unknown[t]
 return 'p',t
def desc(row):return [name(x)for x in sorted(row)]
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
 assert not any(lo),(q,z,deg,[desc(x)for x in lo])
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

def primary(n,s):
 return [[c(q,p) for q in Q[n,s]]for p in P[n,s]]
def second(n,s):
 return [[v('m',q,p)for q in Q[n-1,s+3]]for p in Q[n,s+1]]
U3=chart_rows()
def image(B,x,h):
 return [xor(B[i][j]for i in bits(x))for j in range(h)]
def uniform_kernel(B):
 ixs={}
 return kernel([sum(1<<ixs.setdefault((j,t),len(ixs))for j,col in enumerate(row)for t in col)for row in B])
def normalize(J,r):
 return J.reduce(r)[0]
def make_bridge(J,which=None):
 for key,chart in U3.items():
  n,s=map(int,key.split(','))
  if which and (n,s)not in which:continue
  if n<low or n>high or s>smax-3 or s<smin-1:continue
  N=primary(n,s);L=primary(n,s+1);O=primary(n-1,s+3)
  D=second(n,s)
  mp=len(Q[n,s]);mh=len(Q[n,s+1]);mt=len(Q[n-1,s+3])
  assert len(N)==chart['source_dimension'] and len(O)==chart['target_dimension']
  Z=chart['source_cycles'];X=uniform_kernel([image(N,x,mp)for x in Z])
  if not X:continue
  DN=[[xor(prod(D[i][j],c0)for i,c0 in enumerate(col)if c0)for j in range(mt)]for col in L]
  # Fixed Moore functionals with D*N0=0, D pullback constant and Ntarget pullback constant on columns and zero on B
  qtests=chart['quotient_tests'];ann=annihilator(qtests,len(O))
  F=uniform_kernel([[col[j] for col in DN]+[col[j]-{0} for col in D+O]+[x for b in ann for x in [xor(O[i][j]for i in bits(b))]]for j in range(mt)])
  for coord in X:
   x=apply(Z,coord);carry=[set()for j in range(mp)];tot=[set()for j in range(mp)]
   for i in bits(x):
    for j in range(mp):carry[j].symmetric_difference_update(prod(tot[j],N[i][j]));tot[j]^=N[i][j]
   assert not any(tot)
   hc=[xor(carry[p[2]]for p,a,d in QD[q] if d==1)for q in Q[n,s+1]]
   for ell in F:
    alpha=sum((0 in xor(col[j]for j in bits(ell)))<<i for i,col in enumerate(O))
    pull=sum((0 in xor(col[j]for j in bits(ell)))<<i for i,col in enumerate(D))
    if not (alpha or pull):continue
    rhs=apply([apply([int(t,16)for t in col],Solver(qtests).coordinates(alpha))for col in chart['columns_hex']],coord)
    lhs={h((n,s+1,j),(n,s,i))for i in bits(x)for j in bits(pull)}^xor(hc[j]for j in bits(pull))
    if not lhs and not rhs:continue
    yield (n,s,x,ell,pull,alpha),lhs,rhs

class Echelon:
 def __init__(self):
  self.piv={}
  self.count=0
 def add(self,row):
  self.count+=1
  row=set(row)
  while row:
   k=max(row)
   if not k:raise ValueError('mixed system inconsistent')
   if k not in self.piv:
    self.piv[k]=tuple(row)
    return
   row.symmetric_difference_update(self.piv[k])
 def reduce(self,row):
  rem=set();row=set(row)
  while row:
   k=max(row)
   if k in self.piv:row.symmetric_difference_update(self.piv[k])
   else:row.remove(k);rem.add(k)
  return rem,None
def run():
 J=Echelon()
 for n in range(high,low-1,-1):
  for s in range(smin,smax+1):
   for q in Q[n,s]:
    for g in range(wid+1):
     for z in P[n+1-g,s-2]:
      for row in mixed(q,z):
       if row:J.add(row)
  if n%5==0:rep(n,J.count,len(J.piv),len(unknown))
 rep('total',J.count,len(J.piv),'nonH',sum(i<HBASE for i in J.piv))
 sy,pt=promoted()
 ans=[];piv={};total=0
 for label,lhs,rhs in make_bridge(J):
  total+=1
  u=J.reduce(lhs)[0]
  if 0 in u:u.remove(0);rhs^=1
  while u:
   k=max(u)
   if k not in piv:
    piv[k]=(tuple(u),rhs)
    break
   a,b=piv[k];u.symmetric_difference_update(a);rhs^=b
  if not u and rhs:
   if sy.add(rhs):ans.append((label,hex(rhs)))
 rep('bridges',total,'extra',len(ans),'different',sum((int(e,16)&pt).bit_count()%2 for a,e in ans))
 name=f'{tag}-{wid}-{low}-{high}-{smin}-{smax}'
 (CERT/('left-hidden-'+name+'.json')).write_text(json.dumps(dict(width=wid,rows=J.count,rank=len(J.piv),bridges=total,extra=ans),indent=1)+'\n')
if __name__=='__main__':run()
