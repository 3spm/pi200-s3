"""Check the two formal primary detectors with the forced Sq^2 edge."""
from pathlib import Path
p = Path(__file__).with_name('replay-orderfour-small-cell-survey.py')
g = {}
exec(p.read_text().split("if '--candidate'", 1)[0], g)
base = {(153,154), (185,186), (184,186), (185,201), (153,185),
        (154,186), (153,186), (153,201)}
for augmented in (False, True):
    D = (153,154,156,184,185,186,201) if augmented else (153,154,184,185,186,201)
    edges = base | ({(154,156)} if augmented else set())
    a = {(i,j):int((D[i],D[j]) in edges) for j in range(len(D)) for i in range(j)}
    assert a in list(g['modules'](D, True))
    bits = (6,) + (0,)*(len(D)-2)
    assert (bits, 2) in set(g['sift'](D, a))
    print(f'PASS {D}: corrected Sq^2 edge and pure bottom mask 6 give apex mask 2')
