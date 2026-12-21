"""Run consecutive full stages, from the preceding checkpoint. Use a dedicated scratch directory."""
import hashlib,subprocess,sys,os,json,time,shutil,struct,datetime
from pathlib import Path as P
def sha(file):
 with open(file,'rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def check(j,offset=200):
 rows=[tuple(map(int,l.split())) for l in open(f'rows{j}.txt')]
 assert [k[1] for k in rows]==list(range(3,offset+2+j))
 assert all(s==j and d==r+z and 0<=h<=z and (a==-1 if t==offset+1+j else a>=0 and (s==0 or r+a==last)) for s,t,a,last,r,d,z,h in rows)
 g=[t for s,t,a,*_ in rows for _ in range(a)]
 path=P(f'stage{j}.bin')
 with open(path,'rb') as f:
  for s,t,a,last,r,d,z,h in rows:
   assert struct.unpack('<iii',f.read(12))==(t,z,h)
   # Skip fresh leads and vectors without loading the dense array.
   for k in range(h):
    x,count=struct.unpack('<II',f.read(8))
    assert 0<count<=(d+63)//64 and (x>>20)<len(g)
    f.seek(count*8,1)
  assert struct.unpack('<%di'%len(g),f.read(4*len(g)))==tuple(g)
  assert struct.unpack('<i',f.read(4))==(len(g),) and not f.read(1)
 files=[path,P(f'rows{j}.txt'),P(f'sq{j}.txt')]
 if P(f'dg{j}.bin').exists():files.append(P(f'dg{j}.bin'))
 summary={'stage':j,'diagonal':rows[-2],'next_kernel':rows[-1],'generators':len(g),'hashes':{p.name:sha(p) for p in files},'timestamp':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 print(summary,flush=True)
 P(f'stage{j}.json').write_text(json.dumps(summary,indent=1)+'\n')
if __name__=='__main__':
 assert __debug__
 if P('PAUSE').exists():
  sys.exit('Paused at a stage boundary. No partial matrix written.')
 start,stop,threads=map(int,sys.argv[1:4])
 offset=int(sys.argv[4]) if len(sys.argv)>=5 else 200
 assert 3<=offset<=210
 for j in range(start,stop+1):
  assert shutil.disk_usage('.').free>6*(1<<30)
  prev=P(f'stage{j-1}.bin');chk=P(f'stage{j-1}.json')
  if j:
   assert prev.exists()
   if chk.exists():assert sha(prev)==json.loads(chk.read_text())['hashes'][prev.name]
  assert not P(f'stage{j}.bin').exists()
  print('Starting',j,datetime.datetime.now(datetime.timezone.utc).isoformat(),flush=True)
  with open(f'rows{j}.txt','w') as f,open(f'log{j}.txt','w') as err:
   subprocess.run(['./compact',str(offset),str(j),str(threads),str(j)],stdout=f,stderr=err,check=True)
  check(j,offset)
  # Retain the last two complete kernel matrices, every minimal generator
  # differential, and archived stage boundaries that support direct checks.
  if j>=3 and j-2>=start and (offset!=200 or (j-2) not in (12,19,22,25,30)) and P(f'stage{j-2}.json').exists():
   P(f'stage{j-2}.bin').unlink()
