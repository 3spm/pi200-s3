"""Check the partial stable nu multiple in filtration 20."""
from pathlib import Path
from tempfile import TemporaryDirectory

import moore

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def main():
    here = Path(__file__).resolve().parent
    moore.changes = []
    moore.stems = (173, 198)
    moore.grades = (15, 30)
    widths = (18, 17, 15, 13, 11, 9, 7, 5)
    with TemporaryDirectory() as td:
        path = Path(td) / 'input'
        moore.write(path)
        moore.st.run(path, here / 'a32nu.hpp', stems=moore.stems,
                     grades=moore.grades, widths=widths, max_gap=len(widths),
                     extended=True)


if __name__ == '__main__':
    main()
