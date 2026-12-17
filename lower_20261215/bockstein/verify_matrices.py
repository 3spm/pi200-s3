"""Verify raw compact DG outputs, binary matrices and low lambda computations."""
from pathlib import Path
import hashlib,json,itertools
here=Path(__file__).resolve().parent
root=here.parent/'root'
def hashfile(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while b:=f.read(1<<18):h.update(b)
 return h.hexdigest()
def apply(a,x):
 y=0
 while x:
  u=x&-x
  y^=a[u.bit_length()-1]
  x^=u
 return y
def comp(a,b):return [apply(a,x) for x in b]
def ker(a):return [x for x in range(1,1<<len(a)) if not apply(a,x)]
def rows(p):
 d={}
 for line in p.read_text().splitlines():
  s,t,v,*_=map(int,line.split())
  if v>=0:d[t-s,s]=v
 return d
def obs(path,d,n,s):
 out=[0]*d
 for line in path.read_text().splitlines():
  m,r,i,j=map(int,line.split())
  if (m,r)==(n,s):
   assert not (out[i]&(1<<j))
   out[i]|=1<<j
 return out
def prods(path,n,s,x,w,r):
 ds={(t,a):d for t,a,d in [tuple(map(int,x.split()))for x in path.with_suffix('.dims').read_text().splitlines()]}
 cov=[tuple(map(int,x.split()))for x in path.with_suffix('.cov').read_text().splitlines()]
 assert any(c[:4]==(n,s,x,r) and c[4]>=w for c in cov)
 out=[0]*ds[r,w]
 for l in path.with_suffix('.prod').read_text().splitlines():
  a,b,c,d,e,j,t=map(int,l.split())
  if (a,b,c,d,e)==(n,s,x,w,r):
   assert not (out[j]&(1<<t))
   out[j]|=1<<t
 return out
def probe(u):
 p=here/f'sus{u}'
 return [obs(p/f,d,u+139,5) for f,d in zip(['one','two','three'],[4,4,4]) if (p/f).is_file()]
def verify_first():
 D=[rows(root/f's{n}'/'rows')[n+139,5] for n in range(61,65)]
 assert D==[4,4,3,3]
 p=here/'sus61'
 assert (here/'u61/results').read_bytes()==(p/'product').read_bytes()
 for s in range(6):
  f=f'dg{s}.bin'
  assert hashfile(here/'u61'/f)==hashfile(p/f)==hashfile(root/'s61'/f)
 A=obs(p/'product',4,200,5)
 e=probe(61)
 inc=obs(p/'inc',4,200,5)
 assert A==[0,3,0,0] and e==[[1,2,4,0]]*3 and inc==[11,2,4,0]
 pairs=[prods(here/f,131,s,1,69,3) for f,s in [('s61c4',2),('p61c4',2),('c4',9)]]
 assert pairs==[[2,8],[2,0],[3,0]]
 assert comp(inc,pairs[0])==pairs[1] and comp(A,pairs[0])==pairs[2]
 Lambda={}
 for k in [4,2,1]:
  t=(here/f'lambda{k}.log').read_text().splitlines()
  a,b=[list(map(int,p.split()[:8]))for p in t[-2:]]
  assert a[0]==76//k-2 and a[6]>0 and b[0]==76//k-1 and b[6]==0
  Lambda[k]=dict(prefix=a[0],columns=a[1],rank=a[2],residual_terms=a[6],first_zero=b[0],zero_columns=b[1],zero_rank=b[2])
 return dict(relative_stem=139,filtration=5,dimensions=D,product_x61=A,
    masks_detected_by_product=[x for x in range(16) if apply(A,x)],
    E61_62=e[0],E61_63=e[1],E61_64=e[2],Moore_inclusion=inc,
    cone_pairing=dict(S61=pairs[0],P61_module=pairs[1],S3=pairs[2]),
    lambda_boundary=Lambda)
if __name__=='__main__':
 print(json.dumps(verify_first(),indent=1))
