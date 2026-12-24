"""Check lower splitting for all 15 formal patterns with the fixed prefix."""
from pathlib import Path
p = Path(__file__).with_name('replay-orderfour-small-cell-survey.py')
g = {}
exec(p.read_text().split("if '--candidate'", 1)[0], g)
out = {}
for r in range(1,16):
    D = (153,154,185,185+r,201)
    patterns = []
    for a in g['modules'](D,True):
        if not (a[0,1] and a[0,2] and a[2,4]):
            continue
        assert ((6,0,0,0),2) in set(g['sift'](D,a))
        patterns.append((a[2,3],a[3,4]))
    assert patterns
    assert r==1 or all(x==0 for x,_ in patterns)
    out[r] = sorted(patterns)
assert [r for r in range(1,16) if not (16-r)&(15-r)] == [8,12,14,15]
assert sum(map(len,out.values()))==20
print(out)
print('PASS: all lower modules split except the allowed degree-one Moore variant.')
