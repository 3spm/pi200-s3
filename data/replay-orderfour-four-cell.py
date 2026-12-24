"""Replay formal primary detectors on two four-cell shapes."""
from pathlib import Path
p = Path(__file__).with_name('replay-orderfour-small-cell-survey.py')
g = {}
exec(p.read_text().split("if '--candidate'", 1)[0], g)
base = {(153,154), (185,201), (153,185), (153,201)}
for gap in (186,193):
    D = (153,154,185,gap,201)
    for top_square in ((0,1) if gap == 193 else (0,)):
        edges = base | ({(193,201)} if top_square else set())
        a = {(i,j):int((D[i],D[j]) in edges) for j in range(len(D)) for i in range(j)}
        assert a in list(g['modules'](D, True))
        assert ((6,0,0,0), 2) in set(g['sift'](D,a))
        print(f'PASS {D}: top square flag {top_square}, bottom mask 6 gives apex mask 2.')
