import sys,os,struct,io,json
from pathlib import Path
from functools import cache
from collections import defaultdict,Counter
if not __debug__: raise RuntimeError("Use assertions")
here=Path(__file__).resolve().parent
source=here.parents[1]/'source'
sys.path.insert(0,str(source/'work/secondary'))
from milnor import Algebra,sub,bits,add
A=Algebra(18);wide=source/'work/wide'
@cache
def count(t,b):
    if not t:return 1
    return sum(count(t-a,a//2)for a in range(min(t,b),(t+1)//2-1,-1))
@cache
def words(t,b=240):
    if not t:return ((),)
    return tuple((a,)+w for a in range(min(t,b),(t+1)//2-1,-1)
                 for w in words(t-a,a//2))
@cache
def coact(w,i,j):
 if j<i:return 0
 if not w:return int(i==j)
 a,*v=w;v=tuple(v);t=sum(v)+a-(j-i)
 if t<0 or t>18:return 0
 r=0
 for h in range(min(a,j-i)//Z*Z,max(-1,a-t-1),-Z):
  if (h//Z)&~((j-h)//Z):continue
  u=coact(v,i,j-h)
  if u:r^=A.mulvec(1,u,a-h,t-a+h)
 return r
def work(tag,cells,tmax=202,cref=169,smax=15,low=185,smin=9):
 A.mulvec=cache(A.mulvec)
 S=max(cells)
 dx={};cyc={};orig={};rows=defaultdict(list)
 G={};C=Counter()
 for f in range(smin-2,smax+2):
    G[f]=[];raw=io.BytesIO((wide/f'dg{f}.bin').read_bytes())
    while h:=raw.read(16):
      s,t,k,z=struct.unpack('<IIII',h);assert (s,k)==(f,len(G[f]))
      n=t-s;i=C[n,s];C[n,s]+=1;G[f].append((n,i))
      g=int.from_bytes(raw.read(8*z),'little')
      if s<smin-1 or n<low-2-S+min(cells) or n>tmax:continue
      col=[]
      cap=t//2;o=0
      for l,(m,q) in enumerate(G[s-1]):
        e=n+1-m
        if e<=0:break
        a=count(e,cap)
        if e<=18+S-min(cells) and m>=low-2-S+min(cells):
          for w in bits((g>>o)&((1<<a)-1)):col.append((m,q,e,words(e)[w]))
        o+=a
      for j in cells:
        t0=t+S-j
        if t0-s<low-2 or t0-s>tmax:continue
        x=(s,t0,-j,j,i)
        cyc[x]=(n,s,i,j);orig[n,s,i,j]=x;rows[s,t0].append(x)
        row=dx[x]={}
        for m,q,e,w in col:
          for k in cells:
            if j-k>e:continue
            if e-j+k>18 or k>j:break
            b=orig.get((m,s-1,q,k))
            if b is None:continue
            u=coact(w,k,j)
            if u:row[b]=row.get(b,0)^u
        for b in list(row):
          if not row[b]:del row[b]
    
 gone={}
 def plus(q,b,v):
  if not v:return
  q[b]=q.get(b,0)^v
  if not q[b]:del q[b]
 def addprod(q,t,v,k,value):
  for b,u in value.items():
   if t-b[1]<=18:plus(q,b,A.mulvec(v,u,t-k,k-b[1]))
 def proj(q,t):
  p={}
  for b,r in q.items():
   if b not in gone:plus(p,b,r)
   else:addprod(p,t,r,b[1],gone[b])
  return p
 for (s,t),X in sorted(rows.items()):
  for x in sorted(X):
   row=dx[x]=proj(dx[x],t)
   basis=[b for b in row if b[1]==t]
   if not basis:continue
   b=max(basis);assert row.pop(b)==1
   gone[x]={};gone[b]=row
   for w in rows[s-1,t]:
    if w in gone and b in gone[w]:
     q=gone[w];assert q.pop(b)==1
     for y,u in row.items():plus(q,y,u)
  for x in X:
   if x in gone:continue
   assert all(b not in gone for b in dx[x])
   z={}
   for b,r in dx[x].items(): addprod(z,t,r,b[1],dx[b])
   assert all(t-s>tmax-1 or b[1]-b[0]<low for b in z),(x,z)
 X=[x for x in sorted(dx)if x not in gone and low<=x[1]-x[0]<tmax and smin<=x[0]<=smax];ids={x:i for i,x in enumerate(X)}
 with open(tag+'.res','w')as f,open(tag+'.ids','w')as g:
  print(smin,smax,low,tmax-1,len(X),file=f)
  ind=Counter()
  for x in X:
   s,t,*_=x; n=t-s;k=ind[n,s];ind[n,s]+=1
   h,s0,i,j=cyc[x]
   print(n,s,k,h,i,j,file=g)
   out=[(ids[b],v)for b,v in dx[x].items()if t-b[1]<=18 and b in ids]
   print(n,s,k,len(out),*(u for p in out for u in p),file=f)
 print(tag,len(X),ind[cref+S,7],ind[cref+S-1,9],flush=True)


Z=1
import tempfile,subprocess
from rp31 import cells,G,hop
def direct():
 # P75 times RP4. Cell (e,j) has degree 75+e+j.
 @cache
 def act(w,e,j):
    if not w:return int((e,j)==(1,4))
    k=w[-1];r=0
    if not k&~j:r^=act(w[:-1],e,j+k)
    if e==0 and not (k-1)&~j:r^=act(w[:-1],1,j+k-1)
    return r
 col=[]
 q=cells(79,10)[1]
 for j in range(1,5):
  for e in (0,1):
   n=75+e+j
   if n>=80:continue
   for i,x in enumerate(cells(n,9)):
    off=sum(count(80-t,44) for t,_ in G[9][:x])
    block=G[10][q][1]>>off
    if sum(act(w,e,j)for k,w in enumerate(words(80-n)) if block>>k&1)%2:
     col.append((e,j,1<<i))
 assert col==[(0,1,2),(1,1,1),(0,2,1)]
 assert hop(171,11,2)==(0,) and hop(171,12,2)==(4,4,0)
 assert hop(170,12,1)==(0,0)
 print('Direct obstruction and primary columns checked',col)

def analyse(tag):
 d=defaultdict(list)
 for line in open(tag+'.ids'):
    n,s,i,h,j,c=map(int,line.split())
    assert len(d[n,s])==i
    d[n,s].append((h,1<<j))
 relations={}
 def parse(col):
    if col is None:return ()
    (n,s,i),(m,t,j)=col
    assert t+2==s
    return m,t,j,n,i
 for row in json.load(open(tag+'.json')):
    raw=list(map(parse,row))
    assert raw[-1]not in relations
    relations[raw[-1]]=raw[:-1]
 @cache
 def reduce(key):
    if key not in relations:return frozenset([key])
    terms=frozenset()
    for a in relations[key]:terms^=reduce(a)
    return terms
 def possible(n,s,x):
    z=d[n,s].index(x)
    return [v for j,v in enumerate(d[n-1,s+2]) if reduce((n,s,z,n-1,j))]

 assert d[182,11]==[(182,1),(179,1),(171,1),(170,1),(170,2)]
 assert len(d[181,13])==19
 for i in (2,4):
    for j in range(19):
      assert not reduce((182,11,i,181,j))
 print('Separate vanishing on both required coordinates, nineteen tests each')

def longer():
 # Check the primary extension on RP31 and the next two cells of its obstruction.
 from rp31 import G,evaluation
 for f,start in [(11,169),(13,168)]:
    if f+1 not in G:
     import struct
     G[f+1]=[]
     with (wide/f'dg{f+1}.bin').open('rb') as stream:
      while b:=stream.read(16):
       s,t,k,h=struct.unpack('<IIII',b)
       assert s==f+1 and k==len(G[s])
       G[s].append((t-s,int.from_bytes(stream.read(8*h),'little')))
    basis=[(n,1<<i)for n in range(start+1,start+32)for i in range(len(cells(n,f)))]
    piv={}
    def rd(v):
      for b,u in sorted(piv.items(),reverse=True):
        if v>>b&1:v^=u
      return v
    for m,g in G[f+1]:
      if m<start+1 or m>=start+31:continue
      o=i=z=0;cap=(m+f+1)//2
      for n,_ in G[f]:
       if n>m:break
       d=m+1-n;a=count(d,cap)
       if n>start:
        assert basis[i][0]==n
        if sum(evaluation(words(d)[j],n-start,1) for j in bits((g>>o)&((1<<a)-1)))%2:z|=1<<i
        i+=1
       o+=a
      if f==11:assert not z&6
      z=rd(z)
      if z:piv[z.bit_length()-1]=z
    if f==11:assert basis[:3]==[(170,1),(170,2),(171,1)]
    else:
      v=[(i,b)for i,b in enumerate(basis)if b[0]in (182,183)]
      assert len(v)==5 and all(rd(1<<i)==0 for i,b in v)
 print('Every obstruction cocycle is zero in the five coordinates of cells 14 and 15')
longer()
direct()
cwd=Path.cwd()
with tempfile.TemporaryDirectory() as tq:
 try:
    os.chdir(tq)
    work('thirteen',range(1,14),tmax=188,cref=169,smax=14,low=151,smin=5)
    cpp=(here.parent/'projective/ksec14.cpp').read_text()
    assert 'M=14;load' in cpp
    Path('sec.cpp').write_text(cpp.replace('M=14;load','M=18;load').replace('pool.size()<65','pool.size()<150'))
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','sec.cpp','-o','sec'],check=True)
    subprocess.run(['./sec',here.parent/'low/power28.alg','thirteen.res','thirteen.json'],check=True)
    analyse('thirteen')
 finally:os.chdir(cwd)
