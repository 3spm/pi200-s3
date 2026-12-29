"""Replay the Moore calculation using exactly the diagram of u.py."""
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    u = runpy.run_path(str(here / 'u.py'))
    primary = u['primary']
    with TemporaryDirectory() as td:
        path = Path(td) / 'input'
        u['make_input'](path)
        u['source']['run'](path, here / 'factor.hpp', stems=primary.stems,
                           grades=primary.grades, widths=u['widths'],
                           max_gap=len(u['widths']), limit=27, extended=True,
                           charts=True, stage_equations=here.parent / '70-grade21/stage.hpp')
