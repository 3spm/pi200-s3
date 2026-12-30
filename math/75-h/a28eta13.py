from pathlib import Path
from a28short import driver,inputs,primary,source,math
from tempfile import TemporaryDirectory
here=Path(__file__).resolve().parent
def run():
    stems=(184,211)
    grades=(18,32)
    widths=(19,18,16,14,12,10,8,6,5,3)
    name="a28eta13"
    primary.stems,primary.grades=stems,grades
    cols,chart=inputs(stems,grades)
    with TemporaryDirectory()as td:
        tmp=Path(td)
        source(tmp)
        path=tmp/'input';alg=primary.Algebra(22)
        with path.open('w') as f:
            driver['tables'](f,alg)
            primary.primary(f,cols,alg,charts=chart,limit=21)
        h=(here/(name+'.hpp')).read_text()
        header=tmp/'report.hpp'
        header.write_text(h.replace('../66-hidden19/',str(math/'66-hidden19')+'/'))
        driver['run'](path,header,stems=stems,grades=grades,widths=widths,max_gap=len(widths),limit=21,extended=True,charts=True,stage_equations=math/'67-chi/refine.hpp')
if __name__=='__main__':run()
