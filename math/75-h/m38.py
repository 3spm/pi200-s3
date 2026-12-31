"""Moore comparison on a second cycle at (192,15)."""
from pathlib import Path
import runpy
from functools import reduce
from operator import xor
from h30B import comparison

if not __debug__:
    raise RuntimeError('Keep assertions enabled')



def counts():
    from w import possibilities
    from c21count import theta
    print('Checkpoint before theta = 0, 192 rows and 26 pairs')
    rows=list(possibilities(before_theta=True,details=True))
    pairs={r[0] for r in rows}
    assert (len(rows),len(pairs))==(192,26)
    allowed=[]
    for d in (0,1):
        branch=[r for r in rows if theta(r)<=1-d<=int(r[6][0]=='I')]
        kept={r[0] for r in branch}
        assert len(kept)==22
        print('PASS fourth differential bit',d,'rows',len(branch),'excluded',sorted(pairs-kept))
        allowed.append(kept)
    assert len(allowed[0]&allowed[1])==18 and set.union(*allowed)==pairs
    rows=list(possibilities(details=True))
    pairs={r[0] for r in rows}
    assert (len(rows),len(pairs))==(120,22)
    print('Current theta = 0, 120 rows and 22 pairs')
    for d,expected in enumerate([(48,16),(120,22)]):
        branch=[r for r in rows if theta(r)<=1-d<=int(r[6][0]=='I')]
        kept={r[0] for r in branch}
        assert (len(branch),len(kept))==expected
        assert pairs-kept==({(25,3),(25,4),(27,3),(28,3),(30,2),(32,1)} if d==0 else set())
        print('PASS fourth differential bit',d,'rows',len(branch),'pairs',len(kept),'excluded',sorted(pairs-kept))


def primary():
    dim, rows = comparison()
    t = rows[198,14,1002,2]
    def entry(n,s,i,k,j):
        return rows[n,s,1000*k+j,i] ^ (t if k==1 and i==j else 0)
    for k,expected in enumerate((2,11,45,0)):
        n = 191 + k//2 + k%2
        values = [reduce(xor,(entry(192,15,i,k,j) for i in (1,2,5)),0)
                  for j in range(dim[n,15])]
        assert expected < 1 << len(values)
        assert values == [(expected >> j) & 1 for j in range(len(values))]
    for n,k,start in [(191,3,1),(192,1,0)]:
        for i in range(start,dim[n,18]):
            assert not entry(n,18,i,k,0)
    print('PASS normalized image (2,11,45,0) and target row')


def signed():
    here = Path(__file__).resolve().parent
    d=runpy.run_path(str(here/'compat.py'))
    run=d['original']
    def test(path,header,**kwargs):
        assert header == here/'compat.hpp'
        # compat sets the wrapper's global. Forward the same translated
        # source directory to the underlying driver.
        run.__globals__['source'] = path.parent
        assert 's.solve(true,l);' not in (path.parent/'test.cpp').read_text()
        run(path,here/'m38.hpp',**kwargs)
    d['replay'].__globals__['original']=test
    d['driver']['run']=d['replay']
    d['base']['main'].__globals__['inputs']=d['inputs']
    d['base']['main']()


if __name__=='__main__':
    primary()
    signed()
    counts()
