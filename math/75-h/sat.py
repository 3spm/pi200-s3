"""Test the low ordinary source in the signed diagram of section 42."""
import gzip
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def main():
    here = Path(__file__).resolve().parent
    source = runpy.run_path(str(here.parent / '42-two-obstructions/replay.py'))
    primary = source['primary']
    primary.stems = (186, 211)
    primary.grades = (15, 29)
    widths = (19, 18, 16, 14, 12, 10, 8)
    folder = here.parent / '42-two-obstructions'
    columns = json.loads(gzip.decompress((folder/'primary.json.gz').read_bytes()))
    eta = [(i, j, v) for n, s, i, terms in columns if (n, s) == (201, 20)
           for d, j, v in terms if d == 2]
    assert eta == [(5, 4, 1)]
    print("PASS primary e sends X19[16] to Z20[32]", flush=True)
    chart = (folder/'ordinary.txt').read_text()
    with TemporaryDirectory() as td:
        path = Path(td) / 'input'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            source['tables'](f, alg)
            primary.primary(f, columns, alg, charts=chart)
        source['run'](path, here / 'sat.hpp', stems=primary.stems,
                      grades=primary.grades, widths=widths,
                      max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    main()
