"""Portable verification of the filtration-31 outgoing loss.

Run with Python 3 and quick31.tar.xz in the same directory.  The affine
equations and the filtered-comparison hypotheses are inputs, as in credit31.md.
"""
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import tarfile

SNAPSHOT = 'de21ef5fcf441fc218ff8e664283d1f4a5871c27da2fe98a5d5fe407b04c7ee3'

def digest(data):
    return sha256(data).hexdigest()

def inputs():
    path = Path(__file__).with_name('quick31.tar.xz')
    assert digest(path.read_bytes()) == SNAPSHOT
    with tarfile.open(path, 'r:xz') as archive:
        files = {m.name:archive.extractfile(m).read() for m in archive}
    hashes = json.loads(files.pop('manifest.json'))
    assert {n:digest(data) for n,data in files.items()} == hashes['payload_sha256']
    reference = json.loads(files['row28_comparison.json'])['sha256']
    for name in ['work/prime2/wid35.res', 'work/lower/m200.res',
                 'work/bound_improvement/ledger/local_nu_baseline18.txt']:
        assert reference[name] == hashes['archive_sha256'][name]
    return files

def dimensions(data):
    counts = Counter()
    for line in data.splitlines():
        n,s,i = map(int,line.split())
        assert counts[n,s] == i
        counts[n,s] += 1
    return counts

def hopf(data, dims):
    header, *lines = data.splitlines()
    lo,hi,m,k,count = map(int,header.split())
    assert len(lines) == count == sum(w for (n,s),w in dims.items() if m<=n<=k and lo<=s<=hi)
    index = []
    h = defaultdict(int)
    for line in lines:
        n,s,i,t,*terms = map(int,line.split())
        assert len(terms) == 2*t and i < dims[n,s]
        for j,v in zip(terms[::2],terms[1::2]):
            a,b,c = index[j]
            assert b+1 == s
            if n == a+1 and v & 1:
                h[a,b,c] ^= 1<<i
        index.append((n,s,i))
    assert len(set(index)) == count
    return lambda n,s:[h[n,s,i] for i in range(dims[n,s])]

def affine(rows):
    # Symmetric difference adds equations. The empty tuple is the constant 1.
    pivots = {}
    def reduce(v):
        while v and max(v) in pivots:
            v ^= pivots[max(v)]
        return v
    for row in rows:
        v = set()
        for term in row:
            v ^= {term}
        v = reduce(v)
        assert v != {()}, "inconsistent affine input"
        if v:
            pivots[max(v)] = v
    def value(term):
        v = reduce({term})
        assert v in (set(),{()}), (term,'not forced')
        return len(v)
    return value

def second(files,*names):
    def term(pair):
        if pair is None:
            return ()
        (m,t,j),(n,s,i) = pair
        assert (m,t) == (n-1,s+2)
        return (n,s,i,j)
    return affine((term(pair) for pair in eq) for name in names for eq in json.loads(files[name]))

def columns(value,dims):
    def matrix(n,s):
        return [sum(value((n,s,i,j))<<j for j in range(dims[n-1,s+2]))
                for i in range(dims[n,s])]
    return matrix

def comparison(data,U,M):
    labels = {0:()}
    ids = {}
    def equations():
        for line in data.splitlines():
            j,n,f,r,c,*indices = map(int,line.split())
            key = (n,f,r,c)
            assert key not in ids and j not in labels
            ids[key] = labels[j] = (j,)
            yield [labels[x] for x in indices]
    value = affine(equations())
    def matrix(n,f):
        return [sum(value(ids[n,f,j,i])<<j for j in range(M[n-4,f-1])) for i in range(U[n,f])]
    return matrix

def apply(cols,x):
    output = 0
    assert x >> len(cols) == 0
    for i,a in enumerate(cols):
        if x>>i & 1:
            output ^= a
    return output

def check():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    files = inputs()
    M = dimensions(files['m200.index'])
    U = dimensions(files['wid35.index'])
    H = hopf(files['mslice.res'],M)
    D = columns(second(files,'mslice.json'),M)
    DC = second(files,'cmslice.json')
    DU = columns(second(files,*['q%d.json'%s for s in range(29,37)]),U)
    V = comparison(files['local_nu_baseline18.txt'],U,M)

    assert DU(200,31) == [8,8,8] and not apply(DU(200,31),5)
    assert DU(200,32) == [0,1,0,0,4,72,0,64,0]
    assert V(200,31) == [9,4,1] and apply(V(200,31),5) == 8
    assert V(199,34) == [8,240,64,16,128,4,256]
    assert D(196,30) == [4,0,4,0] and D(197,28) == [0,0,5,0,0]
    assert H(196,30) == [0]*4
    assert H(196,31) == [0,8,0,0,0,0,0,8]

    # Identify surviving bottom and top coordinates of the minimized cone.
    C = defaultdict(list)
    for line in files['cmeta.ids'].splitlines():
        n,s,j,cell,k = map(int,line.split())
        assert j == len(C[n,s])
        C[n,s].append((cell,k))
    cone_dims = dimensions(b'\n'.join(b' '.join(line.split(None,3)[:3])
                                     for line in files['cmslice.res'].splitlines()[1:]))
    for key in [(198,30),(197,32)]:
        assert cone_dims[key] == len(C[key])
    def offset(n,s):
        return sum(M[m,s] for m in range(n))
    origin = offset(196,30)
    assert origin == 403
    assert C[198,30] == [(0,j) for j in (413,415,416,417,418,419)] + [(1,j) for j in range(403,407)]
    lift = C[198,30].index((1,origin+3))
    assert lift == 9
    origin = offset(197,32)
    assert origin == 393
    assert C[197,32] == [(0,j) for j in (393,394,395,397,398,399,400)] + [(1,j) for j in range(379,384)]
    assert [DC((198,30,lift,C[197,32].index((0,origin+i)))) for i in (1,4)] == [1,0]
    assert D(197,32) == [0,8,2,0,8,0,0,2]
    for w in range(1<<M[197,32]):
        if (w & 18) == 2:
            assert apply(D(197,32),w) & 8
    assert H(195,33) == [0,0,8,0,0,0,0,0,0]
    assert D(196,31) == [8,16,0,0,64,0,0,256]
    assert not any(apply(H(195,33),b) for b in D(196,31))
    assert not any(apply(D(197,32),h) for h in H(196,31))
    # DW = H d3_M(8) on raw symbols. Naturality modulo D boundaries suffices.
    assert [apply(H(195,33),v) for v in V(199,34)] == [0,0,0,0,0,8,0]
    assert not any(v & 32 for v in DU(200,32))

    chart = json.loads(files['chart20031.json'])
    assert chart['source_cycles'] == [3,5] and chart['quotient_tests'] == [2,16,32]
    assert chart['source_B2_lower'] == [6] and chart['target'] == [199,34]
    assert int(chart['columns_hex'][1][2],16) == 1<<2381
    ledger = {r['filtration']:r for r in json.loads(files['current_budget.json'])['rows']}
    assert 'p31, located by compatible doubling' in ledger[30]['reasons']
    assert [ledger[31][k] for k in ['E2','out','in','residual','extra_out','extra_in',
                                    'length_cap_before_m19_allocation']] == [3,1,1,1,0,0,1]
    print('U(200,31) mask 5 maps to M(196,30) mask 8.')
    print('The cone forces H d3_M(8) = 8, so d3_U(5) has bit 32 at U(199,34).')
    print('Variable 2381 = 1. Remaining filtration-31 length and generator caps drop from 1 to 0.')
    return 2381

if __name__ == '__main__':
    check()
