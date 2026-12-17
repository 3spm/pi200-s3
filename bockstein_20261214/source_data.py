"""Read original resolution slices and project the shared affine correction system."""
import json
import hashlib
import gzip
from collections import Counter
from functools import cache
from pathlib import Path

from inputs import ROOT, CERT, SNAPSHOT
from binary import bits

DATA = CERT / 'affine.json.gz'
LOW, HIGH = 10, 35
LEFT, RIGHT = 192, 204


def primary(paths):
    dims, operations = {}, {}
    for path in paths:
        with path.open() as f:
            lo, hi, left, right, count = map(int, f.readline().split())
            generators, arrows = [], []
            local = Counter()
            for line in f:
                n, s, i, num, *terms = map(int, line.split())
                assert len(terms) == 2*num and local[n, s] == i
                generators.append((n, s, i))
                local[n, s] += 1
                if n < LEFT:
                    continue
                for idx, coeff in zip(terms[::2], terms[1::2], strict=True):
                    m, t, j = generators[idx]
                    assert t + 1 == s
                    if m == n:
                        assert coeff == 1
                        arrows.append((m, t, j, 1 << i))
            assert len(generators) == count
        maps = {(n, s): [0]*local[n, s] for n in range(LEFT, RIGHT+1) for s in range(lo, hi)}
        for n, s, i, value in arrows:
            maps[n, s][i] ^= value
        for k in maps:
            if k in operations:
                assert operations[k] == maps[k]
            operations[k] = maps[k]
        for n in range(LEFT, RIGHT+1):
            for s in range(lo, hi+1):
                k = n, s
                assert dims.setdefault(k, local[k]) == local[k]
    return dims, operations


def projected(paths, dims):
    pivots = {}
    total = 0
    tags = ('u','uh1','uh2')
    for path in paths:
        with path.open() as stream:
            for eq in json.load(stream):
                total += 1
                terms = set()
                for symbol in eq:
                    if symbol is None:
                        terms.symmetric_difference_update([()])
                        continue
                    (m, t, j), (n, s, i) = symbol
                    op = m + 1 - n
                    assert t == s+2 and 0 <= op < len(tags)
                    terms.symmetric_difference_update([(tags[op], n, s, i, j)])
                while terms:
                    key = max(terms)
                    assert key, 'inconsistent secondary equations'
                    if key not in pivots:
                        terms.remove(key)
                        pivots[key] = terms
                        break
                    terms.remove(key)
                    terms.symmetric_difference_update(pivots[key])

    @cache
    def normal(atom):
        if atom not in pivots:
            return frozenset([atom])
        result = set()
        for item in pivots[atom]:
            result.symmetric_difference_update(normal(item))
        return frozenset(result)

    matrices = {}
    params = set()
    last = max(s for n,s in dims)
    for n in range(LEFT+1, RIGHT+1):
        for s in range(LOW, last-1):
            for degree in (0, 1):
                m = n+degree-1
                cols = [[normal((tags[degree], n, s, i, j)) for j in range(dims[m,s+2])]
                        for i in range(dims[n,s])]
                matrices[n,s,degree] = cols
                for col in cols:
                    for v in col:
                        params.update(v)
    variables = sorted(params - {()})
    to_id = {name: i for i, name in enumerate([()] + variables)}
    packed = {key: [[sum(1 << to_id[k] for k in entry) for entry in col] for col in cols]
              for key, cols in matrices.items()}
    return packed, variables, total, len(pivots), normal


def make_data(extra=(), output=DATA):
    raw = json.loads((ROOT / SNAPSHOT / 'beta_homology_raw.json').read_text())
    work = ROOT/'work'
    paths = [work/name for name in raw['input_sha256']]
    for path, digest in zip(paths, raw['input_sha256'].values(), strict=True):
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    paths.extend(extra)
    dims, primary_maps = primary([p for p in paths if p.suffix == '.res'])
    mats, names, count, pivot_count, normal = projected([p for p in paths if p.suffix == '.json'], dims)
    if not extra:
        assert (count, pivot_count) == (340688, 68047)
    for row in raw['primary_h0'].values():
        assert primary_maps[row['n'],row['s']] == row['columns']
    for row in raw['secondary_maps'].values():
        key = (*row['source'],row['operation'])
        cols = mats[key]
        assert len(cols) == row['source_dimension'] and dims[tuple(row['target'])] == row['target_dimension']
        for a, b in zip(cols, row['affine_entries'], strict=True):
            for x, symbols in zip(a, b, strict=True):
                compare = set()
                for term in symbols:
                    compare.symmetric_difference_update(normal(tuple(term)) if extra else [tuple(term)])
                assert {(() if i == 0 else names[i-1]) for i in bits(x)} == compare
    entry = dict(equations=count, rank=pivot_count, variable_names=names, checked_sources=raw['input_sha256'],
                 additional_sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in extra},
                 dimensions=[[n,s,d] for (n,s),d in dims.items()],
                 h0=[[n,s,v] for (n,s),v in primary_maps.items()],
                 correction=[[n,s,k,[[hex(x) for x in col] for col in cols]] for (n,s,k),cols in mats.items()])
    output.write_bytes(gzip.compress(json.dumps(entry,separators=(',',':')).encode(), mtime=0))
    print('Projected',count,'equations with',pivot_count,'pivots onto',len(names),'variables')
    print('Matched every original H, D, T affine entry in the interrupted checkpoint.')


class Family:
    def __init__(self, file=DATA):
        d = json.loads(gzip.decompress(Path(file).read_bytes()))
        self.names = [()] + [tuple(t) for t in d['variable_names']]
        self.dim = {(n,s):v for n,s,v in d['dimensions']}
        self.h = {(n,s):v for n,s,v in d['h0']}
        self.m = {(n,s,k):[[int(x,16) for x in c] for c in v] for n,s,k,v in d['correction']}

    def columns(self, n, s, k, point=1):
        return [sum(((x & point).bit_count() & 1) << i for i,x in enumerate(col))
                for col in self.m[n,s,k]]


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    make_data()
