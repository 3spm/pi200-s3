"""Compare the five raw lift tests for z23 on one signed diagram."""
from pathlib import Path
import h30sigma

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

if __name__ == '__main__':
    h30sigma.widths = h30sigma.widths[:7]
    h30sigma.main(Path(__file__).resolve().with_suffix('.hpp'))
