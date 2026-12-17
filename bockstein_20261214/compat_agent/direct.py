"""Replay the incoming f17 certificate, or rebuild from the archived U resolution.

 python3 -B direct.py
 python3 -B direct.py --rebuild ~/Downloads/Pi200-work-log.zip
"""
from pathlib import Path
from zipfile import ZipFile
from collections import defaultdict
import argparse, gzip, hashlib, json

root=Path(__file__).resolve().parent
P='work/prime2/w27.res'
V='higher_comparison_workspace/secondary_extension/u_v8_28.json'
BUNDLE=root/'f17_inputs.json.gz'
PROOF=root/'f17_xor.json'
def sha(x):return hashlib.sha256(x).hexdigest()
def parity(terms):
 out=set()
 for k in terms:out.symmetric_difference_update([k])
 return out
def terms(line):
 return [() if e is None else (*e[0],*e[1])for e in json.loads(line.strip().rstrip(b','))]
def readP(buf):
 R=defaultdict(list);G=[];B=defaultdict(list)
 for line in buf.splitlines()[1:]:
  n,s,i,count,*tail=map(int,line.split());r=n,s,i
  assert len(tail)==2*count and i==len(R[n,s])
  G.append(r);R[n,s].append(r)
  for k,w in zip(tail[::2],tail[1::2]):
   t=G[k];d=n+1-t[0]
   assert t[1]==s-1 and d>0
   if w and d<=5:B[t].append((r,w,d))
 return R,B

def needed(raw):
 R,B=readP(raw)
 def hop(n,s,k):
  return [sum(1<<u[2]for u,v,d in B[t]if d==k and v&1) for t in R[n,s]]
 x,y,m=(201,14,3),(199,14,5),(202,15,5)
 assert [r for r in B[x]if r[0][0]<=202]==[(m,1,2)]
 assert [r for r in B[y]if r[0][0]<=202]==[(m,3,4)]
 assert not [r for r in B[m]if r[0][0]<=202]
 assert hop(201,14,2)==[0,0,0,32,64,0,0]
 assert hop(199,14,4)==[4,8,0,0,0,32,0,0]
 assert hop(201,15,2)==[8,0,0,0,0]
 assert hop(199,15,4)==[6,0,8,0,0,0,0,0,0]
 assert hop(200,17,2)==[0,32,0,32,224,32,64]
 assert hop(198,17,4)==[8,0,0,16,0,0]
 assert [len(R[t])for t in [(200,16),(198,16),(202,16),(201,18),(201,15)]]==[4,11,4,8,5]
 # Projected primary tests.
 assert all(not (v&7).bit_count()%2 for v in hop(201,15,2)+hop(199,15,4))
 def pull(z):return sum(bool(v&64)<<j for j,v in enumerate(z))
 assert pull(hop(200,17,2))==80 and pull(hop(198,17,4))==0
 def coeff(t,a,j):return (a,t[1]+2,j,0,*t)
 goals={}
 for t in (x,y):
  for row in R[t[0]-1,16]:
   goals[f'cycle_{t[0]}_{row[2]}']={coeff(t,row[0],row[2])}
 for t in R[202,16]:
  goals[f'Dw_{t[2]}']={coeff(t,201,6)}^({()}if t[2]in (0,1,2)else set())
 for t in R[201,15]:
  goals[f'DB_{t[2]}']={coeff(t,200,j)for j in (4,6)}
 goals['joint']={coeff(t,202,j)for j in (0,1,2)for t in (x,y)}|{()}
 assert len(goals)==25
 return goals

def rebuild(src):
 with ZipFile(src)as z:
  raw=z.read(P)
  goals=needed(raw)
  lines=[];checksum=hashlib.sha256()
  for i,line in enumerate(z.open(V)):
   checksum.update(line)
   if i<=43782:lines.append(line)
 proof=defaultdict(list)
 for i in range(len(lines)-1,0,-1):
  r=terms(lines[i])
  for k,v in goals.items():
   if r[-1] in v:
    v.symmetric_difference_update(parity(r));proof[k].append(i)
 assert all(not v for v in goals.values())
 ids=sorted({i for rows in proof.values()for i in rows})
 bundle={'primary':raw.decode(),'secondary':{str(i):lines[i].decode()for i in ids}}
 compressed=gzip.compress(json.dumps(bundle,separators=(',',':')).encode(),mtime=0)
 BUNDLE.write_bytes(compressed)
 receipt={'scope':'Incoming f17 via the common top of eta and nu. Only width-28 unstable secondary equations and a primary resolution.',
          'sha256':{P:sha(raw),V:checksum.hexdigest(),BUNDLE.name:sha(compressed)},
          'indices':'One-based JSON row numbers. The first data row follows an opening bracket line.',
          'proof':{k:sorted(r)for k,r in sorted(proof.items())}}
 PROOF.write_text(json.dumps(receipt,indent=1)+'\n')
def replay():
 compressed=BUNDLE.read_bytes()
 record=json.loads(PROOF.read_text());proof=record['proof']
 assert sha(compressed)==record['sha256'][BUNDLE.name]
 bundle=json.loads(gzip.decompress(compressed));raw=bundle['primary'].encode()
 assert sha(raw)==record['sha256'][P]
 goals=needed(raw);assert goals.keys()==proof.keys()
 rows={int(i):terms(line.encode())for i,line in bundle['secondary'].items()}
 assert set(rows)=={i for ids in proof.values()for i in ids}
 for key,expected in goals.items():
  assert parity(t for i in proof[key]for t in rows[i])==expected,key
 assert len(proof['joint'])==101 and len(rows)==210
 print('PASS',len(goals),'exact XOR proofs;',len(rows),'distinct archived equations;',len(proof['joint']),'in joint parity.')
 print('D2 cycles x=8@U(201,14), y=32@U(199,14). Common primary term 32@U(202,15).')
 print('[7](V^2 x + V^4 y)=1. D2^*[64]=7. eta^*[64]=80. nu^*[64]=0. [80]B2=0.')
 print('Conditional differential: [80]d3 x=1 in U(200,17)/B2.')
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--rebuild',type=Path,help='re-extract all checked equations from Pi200-work-log.zip')
 args=parser.parse_args()
 if args.rebuild:rebuild(args.rebuild)
 replay()
