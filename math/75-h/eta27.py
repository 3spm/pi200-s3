"""The connecting tests on eta from filtration 16 in degree 199."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import h30sigma
import a28T14

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
math = here.parent
setup = h30sigma.setup


def header(tmp, tag):
    f = tmp/'eta27.hpp'
    extra = 'bar27(c);' if tag == 'upper' else ''
    f.write_text(f'''#include "{math/'66-hidden19/sigma_common.hpp'}"
#include "{here/'eta27.hpp'}"
void check(const Computation& c){{{tag}27(c);{extra}}}
''')
    return f


def small(tag, tmp, report):
    low = tag == 'low'
    if low:
        stems, grades, limit = a28T14.stems, a28T14.grades, a28T14.limit
        columns, chart = a28T14.inputs()
        widths = a28T14.widths
        stage = tmp/'stage.hpp'
        stage.write_text('if(g==3){\n'
                         '    for(Id k:{1158,2182,2184,2294,2295,2301,1508,2106,2107})\n'
                         '        equations.add({ring.variable(30,k)});\n'
                         '}\n#include "'+str(math/'69-incoming/stage.hpp')+'"\n')
    else:
        stems, grades, limit = (184,210), (16,30), 21
        widths = (19,18,16,14,12,10,9,8,7)
        shifts = ((199,18,4,28),(199,19,1,23),(198,28,8,12))
        data = setup['inputs'](stems,grades,limit)
        columns, chart = setup['change'](*data,*shifts)
        assert setup['change'](columns,chart,*reversed(shifts)) == data
        stage = math/'67-chi/refine.hpp'
    primary = a28T14.p if low else setup['primary']
    driver = a28T14.driver if low else setup['driver']
    primary.stems,primary.grades = stems,grades
    (a28T14.source if low else setup['source'])(tmp)
    path = tmp/'input'
    with path.open('w') as f:
        alg = primary.Algebra(max(limit,22))
        driver['tables'](f,alg)
        primary.primary(f,columns,alg,charts=chart,limit=limit)
    driver['run'](path,report,stems=stems,grades=grades,
                  widths=widths,max_gap=len(widths),limit=limit,
                  extended=True,charts=True,stage_equations=stage)


if __name__ == '__main__':
    for tag in sys.argv[1:] or ['low','middle','upper']:
        assert tag in ('low','middle','upper')
        with TemporaryDirectory() as td:
            tmp = Path(td)
            report = header(tmp,tag)
            if tag == 'upper':
                h30sigma.main(report)
            else:
                small(tag,tmp,report)
