"""The comparison R on T33[4] and T33[32]."""
import gzip,json,sys,subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
here=Path(__file__).resolve().parent
math=Path.cwd()/'math'
sys.path.insert(0,str(math/'75-h'))
import h30sigma
from jx19 import prepare,v23,edit
def comparison(folder):
 src=prepare(folder)
 alg=folder/'alg'
 v23.table(alg,16)
 c=(math/'57-moore/compare.cc').read_text()
 c=edit(c,'if((x.n>=ceilingN','if(d+(x.i>=1000)>12 && (n<186 || x.s<12))return;\n if((x.n>=ceilingN')
 c=edit(c,'x.s>20','x.s>37')
 out=folder/'r'
 subprocess.run([v23.build(c,folder),alg,src,src,'213','36','16','4','1','320',out],check=True)
 rows=v23.upper.comparison.read(out)
 for i in (2,5):
  assert rows[198,33,6,i] or i==5
  assert all(not r for (n,s,j,l),r in rows.items() if (n,s,l)==(198,33,i) and j<1000 and not (i==2 and j==6))
 print('PASS primary R on T33[4,32]')
def ordinary(tmp):
 setup=h30sigma.setup
 primary=setup['primary']
 driver=setup['driver']
 stems,grades=(183,214),(21,37)
 limit,widths=21,(19,18,16)
 lo,hi=stems
 first,last=grades
 raw={}
 for sub in ('70-grade21/primary','73-doubles/extra','71-unit2/primary'):
  for n,s,i,v in json.loads(gzip.decompress((math/(sub+'.json.gz')).read_bytes())):
   if lo<=n<=hi and first<=s<=last:
     row=sorted([d,j,m] for d,j,m in v if s>first and d<=limit and n+1-d>=lo)
     assert raw.setdefault((s,n,i),row)==row
 columns=[[n,s,i,v] for (s,n,i),v in sorted(raw.items())]
 chart=setup['inputs'](stems,grades,limit)[1]
 setup['source'](tmp)
 primary.stems,primary.grades=stems,grades
 header=tmp/'report.hpp'
 header.write_text((here/'q33.hpp').read_text().replace('../66-hidden19/',str(math/'66-hidden19')+'/'))
 path=tmp/'input'
 with path.open('w')as f:
  alg=primary.Algebra(22)
  driver['tables'](f,alg)
  primary.primary(f,columns,alg,charts=chart,limit=limit)
 driver['run'](path,header,stems=stems,grades=grades,widths=widths,max_gap=len(widths),limit=limit,extended=True,charts=True,stage_equations=math/'67-chi/refine.hpp')
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Keep assertions enabled')
 with TemporaryDirectory()as td:
    folder=Path(td)
    if 'ordinary' not in sys.argv:comparison(folder)
    if 'primary' not in sys.argv:ordinary(folder)
