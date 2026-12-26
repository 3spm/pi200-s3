"""Check the displayed identities against the saved new equation subsets."""
import gzip,json
from pathlib import Path
from functools import cache
if not __debug__:raise ValueError('Enable assertions.')
def check(case,N):
    data=json.loads(gzip.decompress(Path(__file__).with_name(case+'.proof.gz').read_bytes()))
    def key(v):return tuple(v)if v is not None else None
    rows={key(r[-1]):tuple(map(key,r)) for r in data['rows']}
    assert len(rows)==len(data['rows'])==N
    @cache
    def value(k):
        if k not in rows:return frozenset([k])
        v=set()
        for i in rows[k][:-1]:v.symmetric_difference_update(value(i))
        return frozenset(v)
    for t,b in data['tests']:
        v=set()
        for k in t:v.symmetric_difference_update(value(key(k)))
        assert v==({None}if b else set())
    print(case,len(data['tests']),'identities from',N,'signed rows')
if __name__=='__main__':
    check('T22',5024)
    check('C18',110)
