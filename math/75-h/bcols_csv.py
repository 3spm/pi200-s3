"""Verify the bundled small table directly against Lin's S0 resolution archive."""
import gzip
import json
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(Path.cwd()/'data/resolutions/secondary'))
from milnor import xi, pwr, parse

def check(archive):
    base = [{0}]
    for d in range(1,26):
        base.append({a+xi(i) for i in range(1,6) if pwr(i)<=d for a in base[d-pwr(i)]})
    nums = {m:(d,j) for d,row in enumerate(base) for j,m in enumerate(sorted(row))}
    counters, pos, rows = Counter(), {}, []
    last = -1
    with ZipFile(archive) as z, z.open(z.namelist()[0]) as f:
        header = f.readline()
        for i,line in enumerate(f):
            p,s,t,k,text = line.split(b',',4)
            p,s,t,k = map(int,(p,s,t,k))
            assert p==i and last<=t and (s,k) not in pos
            last = t
            if t>248:
                break
            n = t-s
            j = counters[n,s]
            counters[n,s]+=1
            pos[s,k] = n,j
            if not(199<=n<=216 and 16<=s<=32):
                continue
            v = {}
            if s>16:
                assert text.startswith(b'"') and text.rstrip().endswith(b'"')
                for summand in text.rstrip()[1:-1].split(b'+'):
                    mon,idx = summand.split(b':')
                    m,b = pos[s-1,int(idx)]
                    d = n+1-m
                    if d>25 or m<177:
                        continue
                    deg,r = nums[parse(list(map(int,mon.split(b','))))]
                    assert deg==d and d>0
                    key = d,b
                    v[key] = v.get(key,0) ^ (1<<r)
            col = sorted([d,b,u] for (d,b),u in v.items() if u)
            rows.append([p,k,n,s,j,col])
    assert rows==json.loads(gzip.decompress((here/'lin-bcols.json.gz').read_bytes()))
    print("PASS",len(rows),"columns agree with the original sphere CSV")
if __name__=='__main__':
    check(Path(sys.argv[1]))
