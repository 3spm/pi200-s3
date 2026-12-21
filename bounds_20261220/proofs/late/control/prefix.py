"""Filter the sphere resolution to rows used by the independent small tests."""
from pathlib import Path
import sys
with open(sys.argv[1],'rb') as src, open(sys.argv[2]) as index, open('first.csv','wb') as raw, open('index.txt','w') as idx:
 for line in index:
  s,t,i,offset,size=map(int,line.split())
  if s>5 or t>96:continue
  print(s,t,i,raw.tell(),size,file=idx)
  src.seek(offset)
  z=src.read(size)
  assert len(z)==size and (s==0 or z.startswith(b'"'))
  raw.write(z)
  raw.write(b'\n')
