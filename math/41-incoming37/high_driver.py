"""Run a signed calculation on a specified window of the resolution."""
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
source = here.parent / "33-secondary"
sys.path.insert(0, str(source))
from pair_tables import tables


def run(input_path, check_hpp, *, stems=(187, 214), grades=(29, 43),
        widths=(16, 15, 12, 8), max_gap=4, extended=False, charts=False,
        limit=21, stage_equations=None):
    """The default uses primary entries only. Longer windows use the extended order."""
    assert 3 <= max_gap <= (12 if extended else 5) and len(widths) == max_gap
    assert stage_equations is None or extended
    assert 0 < stems[0] < stems[1] and 0 < grades[0] < grades[1]
    assert all(type(x) is int for x in (*stems, *grades, *widths))
    # A secondary equation in degree d uses triple products of total
    # degree d+1. The last equation has d = secondary_width+1.
    assert type(limit) is int and 27 >= limit >= widths[0]+2
    assert widths[0] > widths[1] >= 0
    assert min(widths) >= 0
    assert all(a >= b+1 for a,b in zip(widths[1:], widths[2:]))
    with tempfile.TemporaryDirectory() as td:
        path = Path(td)
        (path / 'window.hpp').write_text(
            f'constexpr int left_stem={stems[0]}, right_stem={stems[1]};\n'
            f'constexpr int first_grade={grades[0]}, last_grade={grades[1]};\n'
            f'constexpr int max_gap={max_gap};\n'
            f'constexpr int secondary_width={widths[0]}, keep_width={widths[1]};\n'
            'constexpr int band_width[max_gap+1]={0,' + ','.join(map(str, (limit,*widths[1:]))) + '};\n')
        exe = path / 'test'
        subprocess.run(['c++', '-std=c++20', '-O3', '-DPI200_WINDOW',
                        *(['-DPI200_EXTENDED'] if extended else []),
                        *(['-DPI200_CHART_INPUT'] if charts else []),
                        *([f'-DPI200_STAGE_EQUATIONS="{Path(stage_equations).resolve()}"']
                          if stage_equations is not None else []),
                        f'-DPI200_CHECK="{Path(check_hpp).resolve()}"',
                        '-I', str(path), str(source / 'test.cpp'), '-o', str(exe)],
                       check=True)
        with Path(input_path).open() as f:
            subprocess.run([str(exe)], stdin=f, cwd=path, check=True)
