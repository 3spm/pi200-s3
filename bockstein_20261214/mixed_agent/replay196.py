"""Portable replay of the two three-cell comparison bridges for outgoing 23 and incoming 26."""
from proof196 import *
from collections import defaultdict,Counter
import argparse
def extract_primary(z):
 output={}
 for tag,path in [('u',PU),('m',PM)]:
  dims=Counter();basis=[];terms=[]
  with z.open(path)as f:
   head=next(f)
   for line in f:
    n,s,j,count,*L=map(int,line.split())
    assert j==dims[n,s]and len(L)==2*count
    dims[n,s]+=1;basis.append((n,s,j))
    for k,b in zip(L[::2],L[1::2]):
     m,t,i=basis[k];assert t+1==s
     if 185<=m<=199 and 18<=t<=25 and n-m+1<=4:terms.append([m,t,n-m+1,i,j,b])
  output[tag]=dict(dims=[[n,s,w]for (n,s),w in dims.items()if 185<=n<=200 and 18<=s<=26],terms=terms)
 for tag,path in [('U','filtration20_26_workspace/root/run430/U_d3_current.json'),('M','work/sub60/moore_d3/solution_joint.json')]:
  data=json.loads(z.read(path))['rows']
  output[tag]={}
  for key in (['196,22','190,21','200,23','201,23']if tag=='U'else['195,21','189,20']):
   r=data[key];output[tag][key]={k:r[k]for k in ['source_cycles','quotient_tests','columns_hex']}
 return output
def q25(z):
 idx={};piv={}
 for path in ['work/bound_improvement/ledger/local_nu_baseline18.txt','work/sub60/operations/nu_low27_width18.txt']:
  tr={0:0}
  for line in z.open(path):
   if not line.strip():continue
   v,n,s,j,i,*rest=map(int,line.split())
   tr[v]=idx.setdefault((n,s,i,j),len(idx)+1)
   row={tr[k]for k in rest}
   while row:
    m=max(row);assert m
    if m in piv:row^=piv[m]
    else:piv[m]=row;break
 reps=[m for m in idx.values()if m not in piv]
 assert len(reps)==97 and reps[24]==idx[175,18,0,3]
 proof=json.loads(z.read('numerical_upper_workspace/differentials/run400/current_relations.json'))
 assert int(proof['comparison_relations_hex'][7],16)==1<<25
 assert proof['deductions'][7]['origin']=={'kind':'d3_naturality','U':'175,18','source_mask':1,'target_test':2}
def check_linear(p,z):
 rec=json.loads((HERE/('proof196.'+{C:'c',M:'m',U:'u'}[p]+'.json')).read_text())
 lines={int(i):v for i,v in rec['lines'].items()}
 if z:
  if p==C:q25(z)
  with z.open(p)as f:
   for i,line in enumerate(f):
    if i in lines:assert lines[i]==(list(map(int,line.split()))if p==C else json.loads(line.rstrip().rstrip(b',')))
    if i>=max(lines):break
 allclaims=list(claims(p))
 assert len(allclaims)==len(rec['proofs'])
 for (a,t),(b,q,ids)in zip(allclaims,rec['proofs']):
  assert json.loads(json.dumps(a))==b and t==q
  res=set()
  for i in ids:
   for k in (lines[i][7:]if p==C else map(vk,lines[i])):res.symmetric_difference_update((k,))
  if p==C:
   assert len(ids)==1
   row=lines[ids[0]]
   assert ck(row)==a
   if a==(0,190,21,0,4,0):
    assert res=={row[0],6400}
    if z:
     assert next(r for i,key,r in getrows(z,C,0)if r[0]==6400)==(6400,175,18,0,0,3,0)
   else:assert res==({0,row[0]}if t else {row[0]})
  else:
   target={a}if isinstance(a[0],int)else set(a)
   if t:target.add(())
   assert res==target
 print('Verified',len(allclaims),'claims with',len(lines),'archive rows in',p)
class Primary:
 def __init__(self,S):
  self.d=Counter({(n,s):w for n,s,w in S['dims']});self.T=S['terms']
 def op(self,n,s,d,k=0):
  Y=[0]*self.d[n,s]
  for m,t,e,i,j,b in self.T:
   if (m,t,e)==(n,s,d):Y[i]^=((b>>k)&1)<<j
  return Y
 def terms(self,n,s,i):
  return [(e,j,b)for m,t,e,a,j,b in self.T if (m,t,a)==(n,s,i)and e<=3]
 def incoming(self,n,s,j):
  return [(e,i,b)for m,t,e,i,a,b in self.T if (m+e-1,t+1,a)==(n,s,j)]
 def out(self,n,s):
  return self.op(n,s,1),self.op(n,s,3,1),self.op(n+1,s,2)
def chart(data,k,n,s,x,t):
 r=data[k][f'{n},{s}'];return int(r['columns_hex'][r['source_cycles'].index(x)][r['quotient_tests'].index(t)],16)
def check(data):
 u=Primary(data['u']);m=Primary(data['m'])
 # Strict primary zero on bottom input. All second components either vanish
 # by the V claims, have zero target, or lie in the displayed eta image.
 assert not u.terms(196,22,1)and not u.terms(190,21,0)
 assert [u.d[n,24]for n in (195,196,198)]==[5,3,0]
 assert [u.d[n,23]for n in (189,190,192)]==[2,1,2]
 assert 2 in u.out(190,22)[2]
 # The selected raw Moore top test has no incoming primary terms of degree
 # <=4. The first comparison triangle can use the literal empty input there.
 assert not m.incoming(194,24,3)and not m.incoming(188,23,0)
 # Widths of C and V claims for the three source and target cells.
 for D,n,s,ds in [(m,192,21,[5,1,6]),(m,186,20,[7,4,5]),(u,195,25,[2,3,6]),(u,189,24,[2,3,4]),(m,192,22,[2,5,4]),(m,186,21,[4,3,6])]:
  assert [D.d[n+j,s]for j in (0,1,3)]==ds
 # Top ambiguity in comparison source is exactly the complement to the
 # surviving top line in each case.
 assert m.out(193,20)==([0]*5,[0,32,0,0,0],[0,4,2,16])
 assert m.out(187,19)==([0]*8,[2,0,10,0,2,0,0,8],[0,4,16,8,0,0])
 # Cycle domain for all possible incoming D2 representatives.
 assert m.out(192,22)==([0]*2,[0]*2,[0]*5)
 assert m.out(186,21)==([0]*4,[0,0,4,4],[0]*3)
 # d1 target annihilation for middle 1 + top 8, or top 1 alone.
 for n,s,f,g in [(192,23,1,8),(186,22,0,1)]:
  H,R,J=m.out(n,s)
  assert all(not((f&h).bit_count()^(g&r).bit_count())&1 for h,r in zip(H,R))
  assert not any((g&j).bit_count()&1 for j in J)
 pairs=[(chart(data,'U',196,22,2,1),chart(data,'M',195,21,8,8)),(chart(data,'U',190,21,1,1),chart(data,'M',189,20,1,1))]
 assert pairs==[(1<<2017,1<<3607),(1<<1661,1<<4690)]
 assert chart(data,'U',200,23,1,4)==1<<923 and chart(data,'U',201,23,1,1)==1<<950
 swarm=HERE.parent/'swarm'
 assert [int(a,16)for a in json.loads((swarm/'mixed196.json').read_text())['xor']]==[x^y for x,y in pairs]
 def row(tag,i):
  return int(json.loads((swarm/(tag+'.json')).read_text())['xor'][i],16)
 if (swarm/'hidden_right.json').exists()and (swarm/'beta.json').exists():
  assert row('hidden_right',723)==(1<<950)^(1<<2017)
  assert row('beta',72)==1^(1<<3607)
  assert row('hidden_right',502)^row('hidden_right',601)==(1<<923)^(1<<1661)
 print('IN26 follows from p2017=p3607, p3607=1 and p950=p2017.')
 print('OUT23 follows from p1661=p4690, p4690=1 and p923=p1661.')
def run(z):
 data=json.loads((HERE/'proof196.primary.json').read_text())
 if z:assert extract_primary(z)==data
 for p in (C,U,M):check_linear(p,z)
 check(data)
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--archive',type=Path,nargs='?',const=ARCH)
 arg=a.parse_args()
 if arg.archive:
  with zipfile.ZipFile(arg.archive)as z:run(z)
 else:run(None)
