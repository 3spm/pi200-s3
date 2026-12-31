"""Check the three-layer comparison for the ordinary unit 8 at 19."""
from pathlib import Path
import h30B
import a28translate19 as a
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def primary(dim, rows):
    def columns(s):
        return [sum(rows[201, s, j, i] << j for j in range(dim[200, s]))
                for i in range(dim[201, s])]
    assert columns(19)[3] == 0
    assert columns(20) == [3, 1, 2, 0, 12, 0]
    assert columns(21) == [1, 0]
    print('PASS primary R at 19, 20 and 21', flush=True)


def run():
    stems, grades = (190,207), (19,23)
    widths = (14,12,10)
    limit = 21
    a.primary.stems,a.primary.grades = stems,grades
    raw, chart=a.inputs(stems,grades,limit)
    columns,charts = a.change(raw, chart,(200,21,16,18))
    assert a.change(columns,charts,(200,21,16,18)) == (raw,chart)
    alg=a.primary.Algebra(22)
    with TemporaryDirectory() as td:
        tmp=Path(td)
        a.source(tmp)
        path=tmp/'input'
        with path.open('w') as f:
            a.driver['tables'](f,alg)
            a.primary.primary(f,columns,alg,charts=charts,limit=limit)
        a.driver['run'](path,a.here/'r19eight.hpp',stems=stems,grades=grades,
                        widths=widths,max_gap=len(widths),limit=limit,
                        extended=True,charts=True)

if __name__ == '__main__':
    primary(*h30B.comparison(32))
    run()
