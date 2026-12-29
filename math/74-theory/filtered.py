"""Project the filtered comparison and the independent test for doubles."""
import csv
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def limits(row):
    a,b,r,h,l,m,n = [int(row[k]) for k in ('a','b','r','A28','A29','A30','A32')]
    _,_,x,y,z = [int(v=='S') for v in row['state']]
    l30 = min(z,1-n)
    l29 = min(y+z,l30+1-l)
    l28 = min(y+z,l29+1-h)
    l20 = min(1+x+y+z,l28+3-r)
    assert 0 <= l30 <= l29 <= l28 <= l20
    assert l20+1-m <= 6-int(row['U'])
    return (a,b),(l20,l28,l29,l30)

def main():
    path = Path(__file__).resolve().parent.parent / '74-global' / 'late_signatures.csv'
    with path.open() as f:
        rows = list(csv.DictReader(f))
        assert all(row['r'] == '1' and int(row['A29']) <= (row['state'][4]=='I') for row in rows)
        data = [limits(row) for row in rows]
    assert len(data) == 981 and len({pair for pair,_ in data}) == 40
    for i,counts in enumerate(([40,40,31,20,11], [40,27,16], [40,27,16], [40,23])):
        assert max(z[i] for _,z in data) == len(counts)-1
        for k,g in enumerate(counts):
            pairs = {pair for pair,z in data if z[i] >= k}
            assert len(pairs) == g
            print((20,28,29,30)[i],k,*[sum(b>=j for a,b in pairs) for j in range(6)])
    print('PASS joint projection of filtered rank tests, 981 signatures')

if __name__ == '__main__':
    main()
