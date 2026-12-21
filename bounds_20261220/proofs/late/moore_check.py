"""Check finite input arithmetic of the Moore-source criterion. No Adams survival claims."""
from itertools import product
from pathlib import Path
import csv
import json
import sys
stem197={
 'C':[0,0,2,5,9,5,10,7,13,15,14,6,5,5,2],
 'D':[0,1,4,0,3,4,2],
 'E':[1],
}
hzero={
 'C':[0,0,0,2,1,0,0,1,1,2,0,1,0,0,0],
 'D':[0,1,0,0,0,0,0],
 'E':[0],
}
if len(sys.argv)>1:
 raw=json.loads(Path(sys.argv[1]).read_text())
 assert raw['third']==stem197['C'] and raw['fourth']==stem197['D']
support196={'C':14,'D':6,'E':1}
support={k:max(support196[k],len(x)-1) for k,x in stem197.items()}
for source,s,layers,losses in [('B',16,'CDE',[1,3,11]),('B',17,'CDE',[1,5,13]),('C',8,'DE',[1,5]),('D',3,'E',[1])]:
 for k,l in zip(layers,losses):
  assert s-l>support[k]
  print(source,s,'through',k,':',s-l,'>',support[k])
n=0
for layer,t in [('C',13),('D',5),('E',0)]:
 v=stem197[layer]; w=hzero[layer]
 assert len(v)==len(w)<=t+2 and w[t]==0
 assert all(w[i]+(w[i-1] if i else 0)<=v[i] for i in range(len(v)))
 n+=sum(v[t:])
 print(layer,'automatic extension rows',v[t:])
assert n==14
assert stem197['D'][3]==0 and hzero['D'][4]==0 and stem197['D'][6:]==[2]
# Upper-pool threshold arithmetic for the three displayed layer tails.
print('candidate pool',n)
print('post-boundary split rank needed for a>=8',next(t for t in range(n+1) if max(3,1+t)>=8))
if len(sys.argv)>2:
 rows=list(csv.DictReader(Path(sys.argv[2]).open()))
 print('working ledger size',len(rows))
 for k in ['a','a+b','a+2b']:
  print(k,'>=8 removes',sum(int(r[k])<8 for r in rows))

for t in range(8,14):
 print('C',t,'cost',hzero['C'][t]+sum(stem197['C'][t+2:]),'capacity',sum(stem197['C'][t:]))
