"""Test the eta product in the signed coordinates of section 69."""
from pathlib import Path
import runpy

if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    replay = runpy.run_path(str(here.parent/'69-incoming/replay.py'))
    replay['main'](here/'check.hpp')
