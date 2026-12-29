"""Check the short relative doubling test at 22. Run from repository root."""
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
m = runpy.run_path("math/60-incoming32/replay.py")
m["check"](here/"half21.hpp", (188, 208), (18, 26), (14, 13, 11),
           "44-doubling", "28", 771)
