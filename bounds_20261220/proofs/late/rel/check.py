from pathlib import Path
import hashlib
from collections import Counter
import os
root=Path(__file__).resolve().parent
os.chdir(root)
def lines(p):
 return [l.split() for l in Path(p).read_text().splitlines() if l.strip()]
def ranks(p,lo,hi):
 ans=Counter()
 for l in lines(p):
  a,s,t,n=map(int,l[:4])
  assert a==3 and 0<=s<=7
  if lo<=t<=hi:
   assert (s,t) not in ans
   ans[s,t]=n
 return ans
def agree(a,b,lo,hi):
 for s in range(8):
  for t in range(lo,hi+1):
   assert a[s,t]==b[s,t], (s,t,a[s,t],b[s,t])
 print('Resolution agrees through',hi,'from',lo)
bv=ranks('bv.out',28,168)
bp=ranks('bp.out',165,210)
agree(bv,bp,165,168)
allrows=ranks('bv.out',28,164)
allrows.update(bp)
agree(ranks('br.out',28,154),allrows,28,154)
agree(ranks('b2.out',28,145),allrows,28,145)
if Path('full.out').exists(): agree(ranks('full.out',28,210),allrows,28,210)
assert all((s,t) in bp for s in range(8) for t in range(202,211))
for n in (197,198,199):
 data=[allrows[s,n+5+s] for s in range(min(7,210-n-5)+1)]
 print('B3 stem',n,'filtration 0 through',len(data)-1,'dimensions',*data)
for p,expected in (('b.res2','abfce3d1a18b33c3cab056a280f2d97828b3b648851984a5c8f4d341b882b9cb'),('probes.bin','88d8d4769ff6e3baad7be3e4c0fbec35650c0185f9bd7c6ae31485199c108f3f')):
 if Path(p).exists():
  actual=hashlib.sha256(Path(p).read_bytes()).hexdigest()
  assert actual==expected,(p,actual)
  print('Checked',p,'SHA-256')
probes={}
for line in lines('extract.out')+lines('extra.out')+lines('extend.out'):
 s,t,n=map(int,line[:3])
 assert allrows[s,t]==n
 probes[s,t]=n
drows={(int(w[0]),int(w[1])):int(w[-1]) for w in lines('../dtest/reverse.out')}
computed={}
for fname in ('small','more','add','m5','m6','m7'):
 ncycles=Counter()
 for line in lines(fname+'.log'):
  if line[0]=='result':
   s,t,m=map(int,line[1:4])
   assert line[4:6]==['check','0']
   ncycles[s,t]+=int(m>0)
 for line in lines(fname+'.out'):
  if line[0]=='rank':
   s,t,n=map(int,line[1:4])
   raw,rank=int(line[5]),int(line[7])
   assert n==probes[s,t] and raw==ncycles[s,t] and 0<=rank<=raw<=n
   computed[s,t]=rank
   if t>=206:
    assert rank==0
    print('Transfer at s,t',s,t,'from D',drows[s-1,t],'to B3',n,'raw',raw,'rank',rank)
  else:
   s,t,n,dim,o,i,h=map(int,line)
   assert n==t-7-s and dim-o-i==h
   if (s,t) in drows: assert drows[s,t]==h
   drows[s,t]=h
assert set(computed)==set(probes)
low={}
for line in lines('../control/control.out'):
 s,t,a,b,pr,br,full,gain=map(int,line)
 assert full-pr-br==gain==computed[s,t]
 low[s,t]=gain
assert len(low)==14 and sum(low.values())==5
print('Independent sphere-resolution control ranks',list(low.values()))

def rank(seq):
 p={}
 for x in seq:
  while x:
   i=x.bit_length()-1
   if i not in p: p[i]=x;break
   x^=p[i]
 return len(p)
ops={}
for line in lines('aops.out')+lines('hop.out'):
 s,t,a,m,n,*row=map(int,line)
 assert m==allrows[s-1,t-a] and n==allrows[s,t] and len(row)==n and max([0]+row)<(1<<m)
 cols=[sum(((x>>i)&1)<<j for j,x in enumerate(row)) for i in range(m)]
 ops[s,t,a]=cols
for s,t in [(6,209),(5,209),(7,210),(6,210)]:
 v=[ops[s,t,a] for a in (1,2,4)]
 print('Operations into',s,t,'ranks',*[rank(w) for w in v],'combined',rank(sum(v,[])))
assert ops[6,209,1][6]==ops[6,209,4][0]==24 and ops[6,209,2][2]==16
assert all(not any(ops[5,209,a]) for a in (1,2,4))
assert rank(ops[7,210,1])==2 and rank(ops[6,210,1])==1
assert not any(any(ops[6,209,a]) for a in (8,16,32,64,128))
assert [sorted(set(ops[5,209,a])-{0}) for a in (8,16,32,64,128)]==[[4],[],[7],[],[4]]
assert [i for i,x in enumerate(ops[7,210,1]) if not x]==[1,2,4]
print('All recorded checks passed.')
