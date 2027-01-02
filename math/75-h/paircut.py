"""Recheck conditional pair exclusions. No signed coefficient is assigned."""
from pathlib import Path
import sys
from itertools import product
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
from xicount import project
from w import possibilities

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def check(rows):
    pairs = {r[0] for r in rows}
    assert len(pairs) == 20
    assert len(rows) in (105,99)
    extra = {(29,0)} if len(rows)==99 else set()
    I = lambda r: int(r[6][0]=='I')
    C = lambda r: int(r[6][3]=='C')
    for name, bit, expected in [
      ('i18', I, [{(28,0)}|extra, {(27,3),(28,3),(30,2),(32,1)}]),
      ('c32', C, [{(26,2),(26,3),(27,3),(28,3)},
                  {(28,0),(29,0),(30,0),(31,0),(32,0),(32,1),(33,0)}])]:
        for value in (0,1):
            left = {r[0] for r in rows if bit(r)==value}
            assert pairs-left == expected[value]
            print(name, value, len(left), 'left, excluded', sorted(pairs-left))
    for i,c in product(range(2),repeat=2):
        left = {r[0] for r in rows if (I(r),C(r))==(i,c)}
        assert len(left)==({105:[15,12,13,10],99:[14,11,13,10]}[len(rows)][2*i+c])
        print('i18',i,'c32',c,len(left),'left')
    assert {r[6] for r in rows if r[0]==(28,3)}=={'CSSCC'}
    assert len([r for r in rows if r[0]==(28,3)])==1

if __name__=='__main__':
    for rows in [list(possibilities(details=True)),[r for r,z in project()]]:
        print(len(rows),'witnesses')
        check(rows)
