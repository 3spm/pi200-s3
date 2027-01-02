"""Relative tests for d-r down through grade 17."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
import h30B
import w23edge

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent


def check(dim,rows):
    h30B.check(dim,rows)
    t=rows[198,14,1002,2]
    for j in range(dim[200,22]):
        assert rows[201,22,j,1]==0
    for j in range(dim[201,22]):
        if j!=4:
            assert rows[201,22,1000+j,1]==(t if j==1 else 0)
    assert dim[201,17]==3
    assert all(rows[201,17,j,0]==0 for j in range(dim[200,17]))
    print('PASS normalized Moore column at 22 and primary R at 17')
    # Test the second and third columns on the first unit independently.
    second,third,end=(Path(w23edge.__file__).resolve().parent.parent/'45-no15/ordinary.txt').read_text().split('-1\n')
    assert not end and '201 17 0 0' in second.splitlines()
    assert '201 17 1 0 0' in third.splitlines()
    print('PASS ordinary second and third columns on unit 1 at 17')


def marked(dim,rows):
    from tempfile import TemporaryDirectory
    tmp=TemporaryDirectory()
    hp=Path(tmp.name)/'dr17.hpp'
    hp.write_text((here/'dr17.hpp').read_text().replace('"../66-hidden19/', '"'+str(Path(w23edge.__file__).resolve().parent.parent/'66-hidden19')+'/'))
    text=Path(w23edge.__file__).read_text().split('if __name__')[0]
    for old,new in [
        ('187, 204, 26, 36','191, 204, 15, 25'),
        ("('44-doubling/primary28'", "('45-no15/primary','44-doubling/primary28'"),
        ("('44-doubling/ordinary28'", "('45-no15/ordinary','44-doubling/ordinary28'"),
        ('len(cells)==2037','len(cells)==1368'),
        ('secondary_width=15, keep_width=13','secondary_width=14, keep_width=12'),
        ('0,21,13,11,9,7,5','0,21,12,10,8,6,4'),
        ("inc=here/'w23edge.hpp'",'inc=Path('+repr(str(hp))+')'),
    ]:
        assert text.count(old)==1
        text=text.replace(old,new)
    ns={'__file__':w23edge.__file__}
    exec(compile(text,w23edge.__file__,'exec'),ns)
    ns['mixed'](dim,rows)
    tmp.cleanup()


if __name__=='__main__':
    data=h30B.comparison(32)
    check(*data)
    marked(*data)
