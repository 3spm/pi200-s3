"""Screen Steenrod modules for small stable source domains and a degree-201 apex."""
from functools import cache
from itertools import combinations,product
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from math import comb
P=Path('bounds_20261220/proofs/degrees/rp31.py').resolve()
g={'__file__':str(P)}
import sys
args=sys.argv[:];sys.argv[:]=sys.argv[:1]
with redirect_stdout(StringIO()):exec(P.read_text().split('for n,s,k,want',1)[0],g)
sys.argv[:]=args
count,words,G,cells=(g[k]for k in ('count','words','G','cells'))
f,top=11,201
def bit(x):return x.bit_count()&1
def xor(xs):
 q=0
 for x in xs:q^=x
 return q
@cache
def adem(d,mid):
 rows=set()
 for a in range(1,d):
  b=d-a
  if a>=2*b:continue
  w=(2<<mid.index(b))if b in mid else 0
  for i,j in enumerate((0,)+mid):
   if j<=a//2 and 0<=a-2*j<=b-j-1 and comb(b-j-1,a-2*j)%2:
    w^=1<<i
  if w:rows.add(w)
 return tuple(sorted(rows))
@cache
def entries(src,target):
 n=target-1;d=target-src;cap=(n+f+1)//2
 if d<=0:return ()
 A=words(d,cap)
 out=[]
 for k in cells(src,f):
  j=sum(count(n+1-l,cap)for l,_ in G[f][:k])
  out.append(tuple(tuple(A[i]for i in range(len(A))if G[f+1][q][1]>>(j+i)&1)for q in cells(n,f+1)))
 return tuple(out)
def matrices(D, a):
 label={x:i for i,x in enumerate(D)}
 @cache
 def ev(w,i):
  n=D[i]
  for d in reversed(w):
   j=label.get(n+d,-1)
   if j<0 or not a[i,j]:return 0
   i=j;n+=d
  return 1
 return { (i,j):[sum((sum(ev(w,i)for w in block)&1)<<k for k,block in enumerate(col))
       for col in entries(D[i],D[j])] for j in range(1,len(D))for i in range(j)}
def sift(D,a):
 N=len(D);M=matrices(D,a); d=[len(cells(x,f)) for x in D[:-1]]
 for bits in product(*(range(1<<i)for i in d)):
  if not any(bits):continue
  def at(j):return xor(x for i in range(j)for k,x in enumerate(M[i,j])if bits[i]>>k&1)
  if any(at(j)for j in range(1,N-1)):continue
  value=at(N-1)
  if value in (1,2):yield bits,value

def modules(D,actual):
 N=len(D)
 pairs=sorted(((i,j)for j in range(1,N)for i in range(j)),key=lambda u:D[u[1]]-D[u[0]])
 powers=lambda d:not d&(d-1)
 flags=[(i,j)for i,j in pairs if powers(D[j]-D[i]) and (not actual or j>i+1 or D[j]-D[i]<=8)]
 rel=[((i,j),adem(D[j]-D[i],tuple(D[k]-D[i]for k in range(i+1,j)))) for i,j in pairs]
 for values in product((0,1),repeat=len(flags)):
  a=dict(zip(flags,values,strict=True))
  for (i,j),R in rel:
   x=sum((a[i,k]&a[k,j])<<(k-i)for k in range(i+1,j))
   if (i,j) in a:x|=a[i,j]
   elif powers(D[j]-D[i]):a[i,j]=0
   else:
    w=next(z for z in R if z&1)
    a[i,j]=bit(w&x)
    x|=a[i,j]
   if any(bit(z&x)for z in R):break
  else:yield a

if '--candidate' in sys.argv:
 D=(153,154,184,185,186,201)
 edges={(153,154),(185,186),(185,201),(153,185),(154,186),(153,186),(153,201)}
 a={(i,j):int((D[i],D[j])in edges)for j in range(1,len(D))for i in range(j)}
 assert a in list(modules(D,True))
 assert ((6,0,0,0,0),2) in set(sift(D,a))
 D=(153,154,156,184,185,186,201)
 edges.add((154,156))
 a={(i,j):int((D[i],D[j])in edges)for j in range(1,len(D))for i in range(j)}
 assert a in list(modules(D,True))
 assert ((6,0,0,0,0,0),2) in set(sift(D,a))
 print("PASS: formal five- and six-cell cochains with bottom mask 6 detect raw mask 2.")
 raise SystemExit
import sys
size=int(sys.argv[1])if len(sys.argv)>1 else 3
actual='--primary-only' not in sys.argv
countD=0;countM=0;hits=[]
def candidates(size):
 if '--brute' in sys.argv:
  yield from (x for x in combinations(range(102,201),size) if any(cells(n,f)for n in x))
  return
 # Every output coefficient is linear in the cochain and needs at
 # least one evaluated primary differential word to be nonzero.
 # Thus the occupied source and every intermediate degree of some
 # such word must occur in the source skeleton.
 seed=set()
 for n in range(102,201):
  for col in entries(n,top):
   for block in col:
    for word in block:
     k=n; used=[k]
     for x in reversed(word):
      k+=x;used.append(k)
     assert k==top
     if len(used)-1<=size:
      seed.add(tuple(used[:-1]))
 # Leftovers can be arbitrary degrees, even those with no f11 row:
 # they may mediate an Adem factor or alter the cocycle condition.
 seeds=sorted(seed,key=lambda a:(len(a),a))
 seeds=[a for i,a in enumerate(seeds)if not any(set(b)<=set(a)for b in seeds[:i])]
 merged=set()
 for a in seeds:
  if len(a)>size:continue
  for b in combinations([k for k in range(102,201)if k not in a],size-len(a)):
   merged.add(tuple(sorted(a+b)))
 yield from sorted(merged)
for inp in candidates(size):
 D=(*inp,top)
 countD+=1
 for a in modules(D,actual):
  countM+=1
  # A detector needs some operation from an occupied source cell to the apex.
  reached={size}
  for i in reversed(range(size)):
   if any(a[i,j] for j in reached):reached.add(i)
  if not any(cells(D[i],f)for i in reached if i<size):continue
  for bits,value in sift(D,a):
   row=(D,[(D[i],D[j])for (i,j),v in a.items()if v],bits,value)
   hits.append(row);print(row,flush=True)
print('cells',size,'ordinary adjacent Hopf restrictions',actual,'domains',countD,'modules',countM,'hits',len(hits),flush=True)
if actual and size in (2,3):assert not hits
if not actual and size==2:assert len(hits)==2 and {h[0] for h in hits}=={(153,185,201)}
