"""Regenerate all three input calculations. Run from pi200-s3 with -B."""
from pathlib import Path
import sys,subprocess
from tempfile import TemporaryDirectory
if not __debug__:raise RuntimeError('Run without -O')
here=Path(__file__).resolve().parent
math=Path.cwd()/'math'
project=math/'75-h'
sys.path.insert(0,str(project))
def ordinary(tmp):
    header=tmp/'core-run.hpp'
    header.write_text(f'#include "{math/"66-hidden19/sigma_common.hpp"}"\n#include "{here/"core.hpp"}"\n')
    path=project/'adj201r.py'
    source=path.read_text()
    assert source.count("here/'adj201r-lift.hpp'")==1
    source=source.replace("here/'adj201r-lift.hpp'",f'Path({str(header)!r})')
    exec(compile(source,str(path),'exec'),{'__file__':str(path)})
def comparison(tmp):
    import jx19
    from pdouble import upper, j34
    src,alg,out=(tmp/name for name in ('res','alg','data'))
    upper.resolution(src)
    jx19.v23.table(alg,12)
    exe=jx19.v23.build(j34.comparison(),tmp)
    def matrix(mode):
        subprocess.run([exe,alg,src,upper.comparison.data/'lin38.res',out,str(mode)],check=True)
        return upper.comparison.read(out)
    h=matrix(1)
    for m in (3,5,6):
        row=[0]*6
        for i in range(3):
            if m & 1<<i:
                for j in range(6):row[j]^=h[200,31,j,i]
        assert row[3]==int(m!=6) and not any(row[k] for k in [0,2,4,5])
    sig=matrix(0)
    for n,s,support in [(198,33,[8,0,20,0,16,16,0]),(199,28,[0,8,8,0,0])]:
        for i,b in enumerate(support):
            for j in range(5):
                if not ((b>>j)&1):assert not sig[n,s,j,i]
    print("PASS sigma H at X31, sigma at Y28 and T33",flush=True)
def stable(tmp):
    import pdouble
    e=pdouble.e
    e.stems=(172,205)
    e.grades=(23,35)
    e.widths=(17,16,14,12,10,8)
    pdouble.prepare(tmp)
    p=tmp/'stable.hpp'
    a=(project/'pdouble.hpp').read_text().replace('_SIGMA_',str(math/'66-hidden19/sigma_common.hpp'))
    pre="""    t.column(cell(197,26,2),196,28,8);
    t.column(U(31,1),195,33,8);
    t.column(U(31,2),195,33,16);
    cout << "PASS d2 images at stable U28 and T33" << endl;
"""
    assert a.count('    List O')==1
    p.write_text(a.replace('    List O',pre+'    List O'))
    e.run(p)
sections={'ordinary':ordinary, 'comparison':comparison,'stable':stable}
if __name__=='__main__':
    if len(sys.argv)==2:
        with TemporaryDirectory() as td: sections[sys.argv[1]](Path(td))
    else:
        for key in sys.argv[1:] or list(sections):
            subprocess.run([sys.executable,'-B',__file__,key],check=True)
