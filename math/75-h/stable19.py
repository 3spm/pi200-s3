"""Check the earlier stable eta reduction through the test at 23."""
from pathlib import Path
from tempfile import TemporaryDirectory
import moore

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

if __name__=="__main__":
    here = Path(__file__).resolve().parent
    moore.stems=(170,198)
    moore.grades=(14,25)
    widths=(13,12,10,8,6)
    with TemporaryDirectory() as td:
        path=Path(td)/'input'
        moore.write(path)
        moore.st.run(path,here/'stable19.hpp',stems=moore.stems,grades=moore.grades,
                     widths=widths,max_gap=len(widths),extended=True)
