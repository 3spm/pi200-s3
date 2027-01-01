from pathlib import Path
import runpy,tempfile
here=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError("Keep assertions enabled")
math=Path.cwd()/'math'
base=runpy.run_path(str(math/'75-h/a28T14.py'))
change=base['chi']['change']
d=base['driver']
p=d['primary']
lo,hi=p.stems=181,208
a,b=p.grades=14,23
widths=(19,18,16,14,12,10,8,6,4)
columns,chart=base['inputs']()
C=[[n,s,i,[v for v in terms if s>a and v[0]<=21 and n+1-v[0]>=lo]] for n,s,i,terms in columns if a<=s<=b and lo<=n<=hi]
H=''
for k,block in enumerate(chart.split('-1\n')[:2],2):
 for line in block.splitlines():
  n,s=map(int,line.split()[:2])
  if lo<n<=hi and a<=s<=b-k:H+=line+'\n'
 H+='-1\n'
changes=[(192,18,1,15),(198,19,4,6),(198,19,32,34)]
C1,H1=change(C,H,*changes)
assert change(C1,H1,*changes[::-1])==(C,H)
with tempfile.TemporaryDirectory()as td:
 q=Path(td)
 base['source'](q)
 path=q/'input'
 with path.open('w')as fout:
  alg=p.Algebra(22)
  d['tables'](fout,alg)
  p.primary(fout,C1,alg,limit=21,charts=H1)
 hdr=q/'check.hpp'
 hdr.write_text('#include "'+str(math/'66-hidden19/sigma_common.hpp')+'"\n'+ '#include "'+str(math/'75-h/a28value13.hpp')+'"\n'+(here/'y20sig.hpp').read_text())
 d['run'](path,hdr,stems=p.stems,grades=p.grades,widths=widths,max_gap=len(widths),limit=21,extended=True,charts=True,stage_equations=math/'67-chi/refine.hpp')
