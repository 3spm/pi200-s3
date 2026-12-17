"""A raw cycle that cannot contribute to any of the three lost split tests."""
from bshort import *
from verify import fixed
from actions import Actions
from contextlib import redirect_stdout
from io import StringIO
sys.path.insert(0,str(here.parent/'hsigma'))
import early
def check():
    s=StringIO()
    with redirect_stdout(s):early.run()
    d=json.loads(s.getvalue())
    assert d==json.loads((here.parent/'hsigma/early.json').read_text())
    assert d['d3_U201_12_on_2']==0
    source=(201,12,1)
    assert not any(early.op(201,12,2)+early.op(201,13,2))
    assert early.cells[202,14]==[(202,14,i)for i in range(3)]
    # Each target is a secondary coefficient in the original resolution.
    paths={}
    for row in (here/'jumpeta.raw').read_text().splitlines():
        if row.startswith('eta_'):
            key,b=row.split()
            assert b=='0' and key not in paths
            paths[key]=[]
        else:
            a,f,i,n,t,j,v=map(int,row.split())
            paths[key].append(((a,f,i),(n,t,j),v))
    assert set(paths)=={'eta_0','eta_1','eta_2'}
    for i,z in enumerate(early.cells[202,14]):
        assert not set(early.DX[z]) & set(early.up[source])
        lhs={early.term(z,source,0)}
        for r in paths['eta_'+str(i)]:lhs.symmetric_difference_update(early.equation(*r))
        assert not lhs
    a=Actions(m)
    assert m.j(201,12)==[4,8]
    assert not any(a.get('coextension',200,12)+a.get('coextension',200,13))
    assert u.m[201,12,0][1]==[0]*7
    assert not any(m.differential(200,12)[3])
    assert [col[9]for col in m.differential(200,12)]==[1,1,0,0]
    assert fixed(u.m[202,15,0])==[0]*7
    assert set(fixed(u.m[202,16,0]))=={0,64}
    q=chart['202,15']
    assert q['target_B2_is_exact'] and q['target_B2_upper']==[64]
    assert q['source_cycles']==units(7)
    raw=[chart_value(q,x,128)for x in q['source_cycles']]
    # The archived rows for the filtration-17 test, plus the sigma proof.
    h=json.loads((old/'swarm/hidden_right.json').read_text())['xor']
    A=promoted()[0]
    for i in [740,898]:A.add(int(h[i],16))
    A.add(1<<2506)
    assert not any(A.reduce(x)for x in raw)
    assert len(m.differential(200,12))==4
    print('PASS Moore row 12, early d3, three hidden eta zeros using',list(map(len,paths.values())),'rows')
if __name__=='__main__':check()
