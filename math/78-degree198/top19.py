from pathlib import Path
import sys
from tempfile import TemporaryDirectory
here=Path(__file__).resolve().parent
math=Path.cwd()/'math'
sys.path.insert(0,str(math/'75-h'))
import h30sigma as h
lo,hi=h.primary.stems=(187,207)
first,last=h.primary.grades=(17,26)
lim=19
widths=(17,15,12,9,7,5)
columns,txt=h.inputs()
columns=[[n,s,i,[v for v in row if v[0]<=lim and s>first and n+1-v[0]>=lo]]for n,s,i,row in columns if lo<=n<=hi and first<=s<=last]
lines=txt.split('-1\n')[:2]
txt=''.join(''.join(l+'\n' for l in block.splitlines() if lo<int(l.split()[0])<=hi and first<=int(l.split()[1])<=last-2-k)+'-1\n'for k,block in enumerate(lines))
change=h.setup['change']
data=change(columns,txt,(201,22,2,10))
assert change(*data,(201,22,2,10))==(columns,txt)
columns,txt=data
with TemporaryDirectory() as td:
    src=Path(td)
    h.setup['source'](src)
    alg=h.primary.Algebra(22)
    path=src/'input'
    with path.open('w') as out:
        h.setup['driver']['tables'](out,alg)
        h.primary.primary(out,columns,alg,charts=txt,limit=lim)
    driver=math/'41-incoming37/high_driver.py'
    ns={'__file__':str(driver)}
    exec(compile(driver.read_text(),str(driver),'exec'),ns)
    ns['source']=src
    header=src/'dump.hpp'
    header.write_text(f'#include "{math}/66-hidden19/sigma_common.hpp"\n'+(here/'top19.hpp').read_text())
    ns['run'](path,header,stems=(lo,hi),grades=(first,last),limit=lim,widths=widths,max_gap=len(widths),extended=True,charts=True,stage_equations=math/'67-chi/refine.hpp')
