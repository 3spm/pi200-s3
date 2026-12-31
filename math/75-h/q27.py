"""Primary checks for a Moore comparison factoring through the Hopf map."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import c20cone as cp
import h30B
if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def qcomparison():
    # Only use the comparison squares through excess n-7.
    path=Path.cwd()/'math/70-grade21/comparison70.py'
    s=path.read_text().split('    for k, mask in enumerate')[0]
    a='    for old, new in ['
    assert s.count(a)==1
    s=s.replace(a,'''    assert code.count("n<4||x.s")==code.count("n-4))")==1
    code=code.replace("n<4||x.s","n<7||x.s").replace("n-4))","n-7))")
'''+a)
    d={'__file__':str(path)}
    exec(compile(s+'    return dim, rows\n',str(path),'exec'),d)
    with TemporaryDirectory() as tmp:
        dim,r=d['transfer'](Path(tmp))
    t=r[200,25,1002,2]
    assert dim[200,30]==7
    for i in range(7):
        assert r[200,30,1000,i]==(t if i==0 else 0)
    print('PASS top reading on X30 reduced to the top reading on X25[4]')


def left():
    cp.lo,cp.hi,cp.a,cp.b=196,201,24,27
    cp.body=cp.body.replace('d<=7','d<=1')
    with TemporaryDirectory() as td:
        tmp=Path(td)
        src,alg=tmp/'res',tmp/'alg'
        cp.v23.upper.resolution(src)
        cp.v23.table(alg,12)
        prog=cp.jcode().replace('top=202, grade=27','top=202, grade=36')
        exe=cp.v23.build(prog,tmp)
        text=subprocess.check_output([exe,alg,src],text=True)
    rows={}
    for line in text.splitlines():
        n,s,i,d,j,k,*q=map(int,line.split())
        rows[n,s,i,d,j,k]=q
    def col(n,s,i,d):
        return [rows[n,s,i,d,j,0] for j in sorted(
            j for (m,r,t,u,j,k) in rows if (m,r,t,u,k)==(n,s,i,d,0))]
    assert col(199,24,1,0)==[[],[],[0]]
    v=col(198,27,1,0)
    assert v and not any(v)
    for d in (0,1):
        v=col(198,27,3,d)
        assert v and not any(v)
    print('PASS J at Y24[2] and J,K at T27[8]')


def right():
    dim,r=h30B.comparison()
    assert dim[200,29]==5 and dim[199,29]==4
    for i,u in enumerate([0,1,4,0,8]):
        for j in range(4):
            if (i,j)==(2,3):continue
            assert r[200,29,j,i]==(u>>j&1)
    # No incoming Sq^1 to bit 1 of X30 on the top cell.
    import h30sigma
    cols,_=h30sigma.inputs()
    v=[terms for n,s,i,terms in cols if (n,s,i)==(200,30,0)]
    assert len(v)==1 and not any(d==1 and z for d,j,z in v[0])
    print('PASS R at X29 and first boundary check at X30')


if __name__=='__main__':
    left()
    qcomparison()
    right()
