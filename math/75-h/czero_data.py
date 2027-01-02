"""Optional comparison with Lin's original CSV and the sphere Adams database."""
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

def primary(archive):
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
            if t>252:
                break
            n = t-s
            j = counters[n,s]
            counters[n,s]+=1
            pos[s,k] = n,j
            if not(199<=n<=216 and 13<=s<=36):
                continue
            v = {}
            if s>13:
                assert text.startswith(b'"') and text.rstrip().endswith(b'"')
                for summand in text.rstrip()[1:-1].split(b'+'):
                    mon,idx = summand.split(b':')
                    m,b = pos[s-1,int(idx)]
                    d = n+1-m
                    if d>25 or m<166:
                        continue
                    deg,r = nums[parse(list(map(int,mon.split(b','))))]
                    assert deg==d and d>0
                    key = d,b
                    v[key] = v.get(key,0) ^ (1<<r)
            col = sorted([d,b,u] for (d,b),u in v.items() if u)
            rows.append([p,k,n,s,j,col])
    assert len(rows)==2115
    old,extra=[],[]
    for p,k,n,s,j,col in rows:
        if 16<=s<=32:
            old.append([p,k,n,s,j,[v for v in col if s>16 and n+1-v[0]>=177]])
        if n<201 or not 17<=s<=32:
            extra.append([p,k,n,s,j,[v for v in col if not 17<=s<=32 or n+1-v[0]<177]])
    assert old==json.loads(gzip.decompress((Path.cwd()/'math/75-h/lin-bcols.json.gz').read_bytes()))
    assert extra==json.loads(gzip.decompress((here/'lin-czero.json.gz').read_bytes()))
    print('PASS 2115 resolution columns through degree 25 agree with the original CSV')

def compare_pages(db):
    """Check every retained second and third constraint in monomial coordinates."""
    from collections import defaultdict
    import czero
    chart=czero.load_s0()
    bs=chart['bullets']
    deg=defaultdict(list)
    for i,z in enumerate(bs):
        deg[round(z['x']),round(z['y'])].append(i)
    arrows={v['i']:v['r'] for v in chart['diffs']}
    def mask(L):
        assert len(set(L))==len(L) and all(0<=i<16 for i in L)
        return sum(1<<i for i in L)
    def value(a):
        return mask([int(i)for i in a.split(',') if i])
    def image(i,r):
        z=bs[i]
        if i in czero.omit[r]:return None
        if z['l']<10000-r:return 0
        if arrows.get(i)!=r:return None
        return mask(z['d'])
    raw=defaultdict(list)
    for n,s,x,y,l in db.execute('SELECT t-s,s,base,diff,level FROM S0_AdamsE2_ss '
                                 'WHERE t-s BETWEEN 166 AND 216 AND s BETWEEN 13 AND 36'):
        raw[n,s].append((value(x),None if y is None else value(y),l))
    counts={2:0,3:0}
    for r in (2,3):
        for n in range(167,217):
            for s in range(13,37-r):
                if not deg[n-1,s+r]:continue
                piv={}
                def reduce(v):
                    while v and v.bit_length() in piv:v^=piv[v.bit_length()]
                    return v
                def put(v):
                    v=reduce(v)
                    if v:piv[v.bit_length()]=v
                if r==3:
                    incoming=[image(i,2)for i in deg[n,s+1]]
                    if None in incoming:continue
                    for q in incoming:put(q)
                for x,y,level in raw[n,s]:
                    if level>10000-r or (level==10000-r and y is None):continue
                    put((x<<16) | (y if level==10000-r else 0))
                for i in deg[n,s]:
                    q=image(i,r)
                    if q is None or (r==3 and image(i,2)!=0):continue
                    assert reduce((mask(bs[i]['b'])<<16)|q)==0,(n,s,i,r)
                    counts[r]+=1
    assert counts=={2:4314,3:1941}
    print("PASS both sources imply all",counts[2],"second and",counts[3],"third readings")


def basis(archive):
    import sqlite3
    db=sqlite3.connect(':memory:')
    if archive.suffix=='.db':
        db.deserialize(archive.read_bytes())
    else:
        with ZipFile(archive) as z:
            db.deserialize(z.read('kervaire/S0_AdamsSS_t261.db'))
    rows=[]
    for n,s,mon,r in db.execute('SELECT t-s,s,mon,repr FROM S0_AdamsE2_basis '
                                'WHERE t-s BETWEEN 166 AND 216 AND s BETWEEN 13 AND 36 ORDER BY id'):
        assert r
        rows.append([n,s,mon,[int(j)-(s<<19) for j in r.split(',')]])
    compare_pages(db)
    db.close()
    assert rows==json.loads(gzip.decompress((here/'lin-czero-e2.json.gz').read_bytes()))
    print('PASS 5424 monomial coordinates agree with the sphere database')

if __name__=='__main__':
    primary(Path(sys.argv[1]))
    basis(Path(sys.argv[2]))
