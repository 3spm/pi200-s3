"""The mixed Moore input for the coefficient on X15[65]."""
from pathlib import Path
import runpy,sys,tempfile
if not __debug__: raise RuntimeError('Keep assertions enabled')
here=Path(__file__).resolve().parent
math=Path('math').resolve()
def comparison():
    sys.path.insert(0,str(math/'75-h'))
    from v23 import upper
    dims,r=upper.compare()
    def col(n,s,u):
        v=0
        for i in range(dims[n,s]):
            if not u>>i&1:continue
            for j in range(dims[n-1,s]):v ^= r[n,s,j,i]<<j
        return v
    assert col(186,13,4)==0 and col(185,14,25)==9
    assert [col(200,15,k) for k in (65,2,4,8,16,32,256)]==[491,2,0,128,0,128,0]
    print('PASS primary R on the two Moore cells and seven initial symbols',flush=True)

def check():
    dr=runpy.run_path(str(math/'54-grade23/replay.py'))
    sp=runpy.run_path(str(math/'69-incoming/replay.py'))['specialize']
    p=dr['primary']
    stems,grades=(182,205),(11,18)
    p.stems,p.grades=stems,grades
    cols,charts=dr['combined']()
    assert [i for n,s,i,v in cols if (n,s)==(185,16)]==list(range(5))
    assert not any(d==1 for n,s,i,v in cols if (n,s)==(185,16) for d,j,z in v)
    second=(math/'45-no15/ordinary.txt').read_text().split('-1\n')[0]
    assert [row for row in second.splitlines()if row.startswith('185 12 ')]==[
            f'185 12 {i} 0' for i in range(5)]
    charts=sp(charts,counts=tuple(len(t.splitlines())for t in charts.split('-1\n')[:2]))
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'input'
        alg=p.Algebra(22)
        with path.open('w')as fp:
            dr['tables'](fp,alg)
            p.primary(fp,cols,alg,charts=charts,limit=21)
        dr['run'](path,here/'a28cone15.hpp',stems=stems,grades=grades,widths=(18,17,15,13),
                  max_gap=4,extended=True,charts=True,limit=21,stage_equations=math/'67-chi/refine.hpp')
if __name__=='__main__':
    check()
    comparison()
