"""The Moore comparison on X31[5]."""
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
 def col(n,s,i,k):
    return {1<<j:r for (a,b,j0,l),r in rows.items() if (a,b,l,j0//1000)==(n,s,i,k) for j in [j0%1000] if r}
 def xor(*vs):
    out={}
    for d in vs:
        for i,v in d.items():out[i]=out.get(i,0)^v
    return {i:v for i,v in out.items() if v}
 def column(n,s,mask,k):
    return xor(*(col(n,s,i,k)for i in range(mask.bit_length())if mask>>i&1))
 tau=rows[198,14,1002,2]
 def C(n,s,b):
    return xor(column(n,s,b,1),{1<<i:tau for i in range(b.bit_length())if b>>i&1})
 def N(n,s,b):
    return xor(column(n,s,b,2),C(n,s,b),{1<<i:1 for i in range(b.bit_length())if b>>i&1})
 p=rows[199,32,2003,1]
 u=rows[199,32,1003,1]
 assert column(200,31,5,0)=={}
 assert column(200,31,5,2)=={1:1,4:1^p}
 assert C(200,31,5)=={4:u}
 assert column(199,32,6,0)=={8:1}
 assert column(199,32,6,2)=={2:1,4:1,8:p}
 assert C(199,32,6)=={8:u}
 lam=rows[200,34,6,1]
 assert column(200,34,6,0)=={8:1,32:1,64:lam}
 assert col(198,33,2,2)=={4:1,32:p,64:lam}
 for i in range(7):
    d=N(198,33,1<<i)
    assert set(d)<={2,32,64}
    assert d.get(32,0)=={2:u^p,5:1}.get(i,0)
    assert not d.get(64,0) or i==2
 for i in range(6):
    d=col(199,33,i,0)
    assert set(d)<={2,32}
    assert d.get(32,0)==int(i==4)
 print('PASS primary comparison on both Moore cells and N at 33')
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
 header.write_text((here/'p31.hpp').read_text().replace('../66-hidden19/',str(math/'66-hidden19')+'/'))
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
