"""Two signed calculations for the filtration-15 cone, run from the root."""
from pathlib import Path
from tempfile import TemporaryDirectory
from a28short import driver, primary, inputs, source, math

here = Path(__file__).resolve().parent


def ordinary():
    primary.stems, primary.grades = (174,214), (9,23)
    widths = (19,18,16,14,12)
    cols,chart = inputs(primary.stems,primary.grades)
    row = "185 12 2 1 1158 8 0"
    assert chart.count(row+"\n")==1
    chart=chart.replace(row+"\n","185 12 2 0 0\n")
    with TemporaryDirectory() as td:
        tmp = Path(td)
        source(tmp)
        path = tmp/"input"
        with path.open("w") as f:
            alg=primary.Algebra(22)
            driver["tables"](f,alg)
            primary.primary(f,cols,alg,charts=chart,limit=21)
        header=tmp/"report.hpp"
        h=(here/"a28four15.hpp").read_text()
        header.write_text(h.replace("../66-hidden19/",str(math/"66-hidden19")+"/"))
        driver["run"](path,header,stems=primary.stems,grades=primary.grades,
                      widths=widths,max_gap=len(widths),limit=21,extended=True,
                      charts=True,stage_equations=math/"69-incoming/stage.hpp")

if __name__=="__main__":ordinary()
