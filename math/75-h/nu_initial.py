"""Short signed right product lifting to grade 22."""
import gzip,json,runpy,tempfile
from pathlib import Path
if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here=Path(__file__).resolve().parent
math=here.parent
dr=runpy.run_path(str(math/'45-no15/replay.py'))
primary=dr['primary']
change=runpy.run_path(str(math/'63-lift185/change.py'))['change']
def check(stems=(182,206),grades=(10,21),widths=(17,16,14,12,10),header="nu_initial.hpp"):
    primary.stems,primary.grades=stems,grades
    lo,hi=stems
    first,last=grades
    raw=json.loads(gzip.decompress((math/'45-no15/primary.json.gz').read_bytes()))
    col=[[n,s,i,sorted(v for v in c if s>first and n+1-v[0]>=lo)]
         for n,s,i,c in raw if lo<=n<=hi and first<=s<=last]
    parts=(math/'45-no15/ordinary.txt').read_text().split('-1\n')
    def retain(line,g):
        n,s=map(int,line.split()[:2])
        return lo<n<=hi and first<=s<=last-g
    chart=''.join(''.join(line+'\n' for line in part.splitlines() if retain(line,g))+'-1\n' for g,part in enumerate(parts[:2],2))
    col,chart=change(col,chart,(192,15,1,11),(193,14,1,3))
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'input'
        alg=primary.Algebra(27)
        with path.open('w') as fp:
            dr['tables'](fp,alg)
            primary.primary(fp,col,alg,charts=chart,limit=27)
        dr['run'](path,here/header,stems=stems,grades=grades,widths=widths,max_gap=len(widths),
                  extended=True,charts=True,limit=27,stage_equations=math/'67-chi/refine.hpp')
def leading():
    data = runpy.run_path(str(math/'60-targets15/upper.py'))
    dims, cells = data['compare']()
    assert dims[196,14] == 3 and dims[197,14] == 5
    assert [sum(cells[200,17,j,i] << j for j in range(dims[199,17])) for i in (0,6)] == [11,8]
    assert [[cells[197,14,j,i] for j in range(3)] for i in range(2)] == [[1,0,0],[0,0,0]]
    print('PASS R on U(197,14)[3]')

if __name__ == '__main__':
    leading()
    check()
