"""Export the free resolution without its bottom h0-line.
Ω² is applied at the point where entries are used in compare.cc.
Source directories may be split before and after a checkpoint.
"""
import sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'secondary'))
from write import *
from tempfile import TemporaryDirectory
M,n,k=map(int,sys.argv[1:4])
A=Algebra(M)
with TemporaryDirectory() as tmp:
 p=Path(tmp)
 for f in range(1,k+1):
  here=root/'run'
  if not (here/f'dg{f}.bin').exists():here=root/'replay'
  for dest,src in [(f'dg{f}.bin',f'dg{f}.bin'),(f'rows{f}.txt',f'rows{f}.txt')]:
   data=here/src
   if not data.exists():data=here/'rows0-11.txt'
   assert data.exists()
   if dest.startswith('rows'):assert any(l.split()[:2]==[str(f),str(n+f)] for l in open(data))
   (p/dest).symlink_to(data)
 res=Res(A,1,k,4,n)
 res.unstable(p)
 extract(res,f'y{n}_{k}.res')
 print('Y',len(res.index),sum(map(len,res.dx.values())))

