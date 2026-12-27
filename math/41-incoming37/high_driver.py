"""Run a signed calculation with only primary entries as input."""
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
source = here.parent / "33-secondary"
sys.path.insert(0, str(source))
from pair_tables import tables


def run(input_path, check_hpp, *, stems=(187, 214), grades=(29, 43),
        widths=(16, 15, 12, 8), max_gap=4):
    """Compile one test with an explicit window. A final width is needed for gap 5."""
    assert max_gap in (3, 4, 5) and len(widths) == max_gap
    assert 0 < stems[0] < stems[1] and 0 < grades[0] < grades[1]
    assert all(type(x) is int for x in (*stems, *grades, *widths))
    assert 21 >= widths[0] > widths[1] and min(widths) >= 0
    assert all(a >= b+1 for a,b in zip(widths[1:], widths[2:]))
    with tempfile.TemporaryDirectory() as td:
        path = Path(td)
        (path / 'window.hpp').write_text(
            f'constexpr int left_stem={stems[0]}, right_stem={stems[1]};\n'
            f'constexpr int first_grade={grades[0]}, last_grade={grades[1]};\n'
            f'constexpr int max_gap={max_gap};\n'
            f'constexpr int secondary_width={widths[0]}, keep_width={widths[1]};\n'
            'constexpr int band_width[6]={0,21,' + ','.join(map(str, widths[1:])) + '};\n')
        exe = path / 'test'
        subprocess.run(['c++', '-std=c++20', '-O3', '-DPI200_PRIMARY_ONLY',
                        f'-DPI200_CHECK="{Path(check_hpp).resolve()}"',
                        '-I', str(path), str(source / 'test.cpp'), '-o', str(exe)],
                       check=True)
        with Path(input_path).open() as f:
            subprocess.run([str(exe)], stdin=f, cwd=path, check=True)
