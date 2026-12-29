"""Length and generator counts for the ordinary stage through 20."""
from collections import Counter
from pathlib import Path
import gzip
import json
import runpy

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

math = Path(__file__).resolve().parents[1]
model = runpy.run_path(str(math / '74-global/inverse.py'))
with gzip.open(math / '45-no15/primary.json.gz') as source:
    cells = [(n, s, i) for n, s, i, _ in json.load(source)]
assert len(cells) == len(set(cells))
raw = Counter(s for n, s, i in cells if n == 200 and s <= 20)
assert raw == dict(enumerate([1, 2, 6, 7, 9, 4, 7, 5, 5, 4], 11))
# Independent outgoing ranks, grouped by (source, target). The source
# at 17 has its second late loss at 22 and all three from 20 are later.
losses = [(11, 13), (12, 17), (13, 18), (14, 16), (14, 17),
          (15, 17), (15, 18), (16, 19), (17, 20), (18, 20)]
assert Counter(t for s, t in losses if s >= 13) == {16: 1, 17: 2, 18: 2, 19: 1, 20: 2}
out = Counter(s for s, t in losses)
prepaid = Counter({16: 1, 17: 2})
for s in range(12, 21):
    second = sum(i == s and t == s+2 for i, t in losses)
    assert raw[s] - prepaid[s] - second == model['cap'][s]
    future = {17: 1, 18: 1, 20: 3}.get(s, 0)
    assert out[s] - second + future == model['outgoing'].get(s, 0)
assert raw[13]-out[13] == 5
for d in (0, 1):
    incoming = prepaid + Counter({18: d, 19: 3, 20: 1})
    through20 = sum(raw.values()) - sum(incoming.values()) - sum(out.values())
    image = through20 - 5
    assert image == sum(model['cap'][s] - model['outgoing'].get(s, 0)
                        - model['incoming'].get(s, 0) for s in range(12, 21)) - d
    doubles = 1-d
    assert (through20 - doubles, image - doubles) == (32, 27)
    assert through20 - 2*doubles == 31+d
    print('PASS i18 =', d, 'lengths', through20, image, 'generators 32 and 27')
