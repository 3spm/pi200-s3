"""The Moore comparison for eta at filtration 18."""
from pathlib import Path
from tempfile import TemporaryDirectory
import moore

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    with TemporaryDirectory() as td:
        path = Path(td)/"input"
        moore.write(path)
        moore.st.run(path,here/"eta18.hpp",stems=moore.stems,grades=moore.grades,
                     widths=moore.widths,max_gap=len(moore.widths),extended=True)
