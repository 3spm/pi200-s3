"""Direct three-equation certificate for the U(172,19)[2] differential."""
from direct import *
AP='higher_comparison_workspace/secondary_extension/'
NP='work/sub60/operations/nu_low27_width18.txt'
paths={'U':P,'M':AP+'m_v8.res','N':NP,'UV':V,'MV':AP+'m_v8_28.json'}
def coeff(n,s,i,d,j):return (n+d-1,s+2,j,0,n,s,i)
def goals(u,m):
 out={'UV':{},'MV':{}}
 for tag,n,s,i in [('UV',172,19,1),('UV',173,20,4),('MV',167,17,0)]:
  R=u if tag=='UV' else m
  for j in range(len(R[n-1,s+2])):out[tag][f'D_{n}_{s}_{i}_{j}']={coeff(n,s,i,0,j)}
 for n,s,j in [(170,18,4),(170,18,1),(171,19,1),(168,19,3)]:
  for i in range(len(m[n,s])):
   out['MV'][f'D_{n}_{s}_{i}_{j}']={coeff(n,s,i,0,j)}^({()}if n==168 and i==1 else set())
 out['MV']['Mr']={coeff(168,18,0,2,4)}
 out['MV']['Ms']={coeff(168,18,0,2,1),coeff(167,17,0,2,1)}
 out['UV']['Us']={coeff(172,19,1,2,0),coeff(173,20,4,2,2),coeff(173,20,4,2,5),()}
 return out
BUNDLE=root/'p583_inputs.json.gz'
PROOF=root/'p583_xor.json'
def primary(a,b,c,equations=None):
 U,Pu=readP(a);M,Pm=readP(b)
 assert [len(M[k])for k in [(167,17),(168,18),(168,19),(167,21),(166,20),(167,18),(170,18),(171,19),(169,20),(170,21)]]==[3,3,5,7,3,4,4,5,6,4]
 assert [len(U[k])for k in ((172,19),(172,20),(171,22),(173,20),(173,21),(174,22))]==[2,4,4,5,3,6]
 direct={}
 for line in c.splitlines():
  k,n,s,j,i,*r=map(int,line.split())
  if r in ([k],[0,k]):direct[n,s,j,i]=int(r[0]==0)
 def col(n,s,i):
  return sum(direct[n,s,j,i]<<j for j in range(len(M[n-4,s-1])))
 def row(n,s,j):
  return sum(direct[n,s,j,i]<<i for i in range(len(U[n,s])))
 assert [col(172,19,i)for i in range(2)]==[0,1]
 assert [col(172,20,i)for i in range(4)]==[20,20,0,4]
 assert row(171,22,3)==4
 assert col(173,20,4)==0
 assert [row(173,21,j)for j in (4,1)]==[0,1]
 assert row(174,22,1)==36
 def eta(n,s):
  return [sum(1<<u[2]for u,w,d in Pm[p] if d==2 and w==1)for p in M[n,s]]
 assert eta(167,17)==[1,0,4] and eta(167,18)==[0,0,8,4]
 assert eta(166,20)==[1,0,32]
 x=(172,19,1);z=(173,20,4);y=(167,17,0);m=(168,18,0);j=(168,19,1)
 assert [(t,d)for t,w,d in Pu[x]if d<=2]==[(z,2)]
 assert not [(t,d)for t,w,d in Pu[z]if d<=2]
 assert [(t,d)for t,w,d in Pm[y]if d<=2]==[(m,2)]
 I=defaultdict(list)
 for p,L in Pm.items():
  for q,w,d in L:I[q].append((p,d))
 assert not [p for p,d in I[j] if d<=4]
 # No signed primary defects in the first Nassau correction and no
 # two-step low path in the second one, including for positive c.
 A,B,H=(169,20,4),(170,21,1),(169,20,1)
 for t,q,hits in [(x,A,[]),(z,B,[A,H]),(x,H,[j])]:
  assert sorted(p for p,d in I[q]if d==2)==sorted(hits)
  for p,d in I[q]:
   if d<=2:
    assert not [r for r,k in I[p]if k<=3-d]
    assert not [r for r,w,k in Pu[t]if k<=3-d]
  assert not [r for r,w,k in Pu[t]if k==1]
 G=goals(U,M)
 if equations is not None:
  # Compute all nonzero contributions to the three signed mixed Sq^2 rows
  # from the parsed primary differentials and the scalar comparison N.
  # All (1,1) contributions vanish since Sq^1 Sq^1 = 0. For the (2,0)
  # and (0,2) terms with a positive comparison coefficient, explicitly
  # require the other factor to be zero among the checked scalar identities.
  def aux(kind,p,q):return (kind,p,q)
  def cycle_zero(kind,p,q):
   assert {coeff(*p,0,q[2])} in G[kind].values() and q[:2]==(p[0]-1,p[1]+2)
  def mixed(t,q):
   n,s,i=t
   assert q[:2]==(n-3,s+1)
   eq=[]
   for r,w,d in Pu[t]:
    if d==2:
     assert w==1
     eq.append(aux('H',r,q))
   for r,d in I[q]:
    if d==2:eq.append(aux('H',t,r))
   for r in M[n-4,s-1]:
    if col(*t)>>r[2]&1:eq.append(aux('MV',r,q))
   for r in U[n+1,s+2]:
    if row(n+1,s+2,q[2])>>r[2]&1:eq.append(aux('UV',t,r))
   for r in M[n-2,s-1]:cycle_zero('MV',r,q)
   for r in U[n-1,s+2]:cycle_zero('UV',t,r)
   return parity(eq)
  raw=[mixed(x,A),mixed(z,B),mixed(x,H)]
  def tag(kind,r):
   def convert(c):
    n,s,i,op,a,b,j=c
    assert op==0 and n==a+1 and s==b+2
    return aux(kind,(a,b,j),(n,s,i))
   return {convert(t)if t else '1' for t in r}
  # Eliminate precisely the three non-scalar identities Mr, Ms and Us.
  raw[0]^=tag('MV',G['MV']['Mr'])
  raw[1]^=tag('UV',G['UV']['Us'])
  raw[2]^=tag('MV',G['MV']['Ms'])
  names={aux('H',z,A):'A',aux('H',z,H):'B',aux('H',x,j):'W',
         aux('UV',x,(173,21,0)):'u',aux('MV',y,j):'v','1':'1'}
  equations.extend({names[key]for key in r}for r in raw)
 return G
def rebuild(src):
 with ZipFile(src)as z:
  a,b,c=[z.read(paths[k])for k in ('U','M','N')]
  G=primary(a,b,c)
  hashes={paths[k]:sha(x)for k,x in zip(('U','M','N'),(a,b,c))}
  bundle={'U':a.decode(),'M':b.decode(),'N':c.decode()}
  proof={}
  for name,gs in G.items():
   lines=[];pass0=True;ck=hashlib.sha256()
   for i,l in enumerate(z.open(paths[name])):
    ck.update(l)
    if i==0:lines.append(l);continue
    if not pass0:continue
    t=terms(l)[-1]
    if t[0]+1-t[4]>2:pass0=False;continue
    lines.append(l)
   e=defaultdict(set)
   for i in range(len(lines)-1,0,-1):
    r=terms(lines[i])
    for k,v in gs.items():
     if r[-1] in v:v.symmetric_difference_update(parity(r));e[k].add(i)
   assert all(not v for v in gs.values())
   hashes[paths[name]]=ck.hexdigest()
   proof[name]={k:sorted(ids)for k,ids in sorted(e.items())}
   bundle[name]={str(i):lines[i].decode()for i in sorted(set().union(*e.values()))}
 data=gzip.compress(json.dumps(bundle,separators=(',',':')).encode(),mtime=0)
 BUNDLE.write_bytes(data);hashes[BUNDLE.name]=sha(data)
 PROOF.write_text(json.dumps({'scope':'Three mixed rows of operation degree two, all primary facts direct. The proof lists one-based raw secondary equation indices.','sha256':hashes,'proof':proof},indent=1)+'\n')
def replay():
 data=BUNDLE.read_bytes()
 cert=json.loads(PROOF.read_text());hs=cert['sha256']
 assert sha(data)==hs[BUNDLE.name]
 obj=json.loads(gzip.decompress(data))
 for k in ('U','M','N'):assert sha(obj[k].encode())==hs[paths[k]]
 rows=[]
 G=primary(*(obj[k].encode()for k in ('U','M','N')),equations=rows)
 for kind,d in G.items():
  raw={int(k):terms(v.encode())for k,v in obj[kind].items()}
  e=cert['proof'][kind]
  assert e.keys()==d.keys()and set(raw)==set().union(*e.values())
  for k,r in d.items():assert parity(t for i in e[k]for t in raw[i])==r
  print('PASS',kind,len(d),'identities using',len(raw),'distinct archived equations.')
 # A, B are the bits 16 and 2 of H(z), W the bit 2 of H(x),
 # v the requested Moore Sq2 value and u the U Sq2 nuisance.
 # The three displayed equations are reduced using the proven U/M facts.
 assert rows==[{'A'},{'A','B','u','1'},{'B','W','u','v'}]
 assert parity(t for r in rows for t in r)=={'W','v','1'}
 print('PASS three mixed rows give W + v = 1.')
 print('D2^[8]=2, eta^[8]=0, N^[8]=4. Conditional [4] d3 U(172,19)[2] = 1.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--rebuild',type=Path)
 args=p.parse_args()
 if args.rebuild:rebuild(args.rebuild)
 replay()
