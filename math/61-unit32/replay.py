"""Check the Moore coextension for X13[32] and the two normalizing products."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '57-moore'))
from replay import ordinary

if __name__ == '__main__':
    ordinary(here / 'check.hpp', widths=(22, 21, 19, 17, 15, 13))
