"""Replay the ordinary Moore tests for starts at 15,16,17."""
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
base = Path("math/75-h").resolve()


def replay():
    d = runpy.run_path(str(base/"compat.py"))
    run = d["original"]

    def test(path, header, **kwargs):
        assert header == base/"compat.hpp"
        inc = path.parent/"rank17cscheck.hpp"
        inc.write_text(f'#include "{base.parent}/66-hidden19/sigma_common.hpp"\n'
                       f'#include "{here}/rank17cs.hpp"\n')
        run.__globals__["source"] = path.parent
        assert "s.solve(true,l);" not in (path.parent/"test.cpp").read_text()
        run(path, inc, **kwargs)

    d["replay"].__globals__["original"] = test
    d["driver"]["run"] = d["replay"]
    d["base"]["main"].__globals__["inputs"] = d["inputs"]
    d["base"]["main"]()


def primary(dim, rows):
    t = rows[198,14,1002,2]
    for b, R, C in [(8,4,8),(16,0,0)]:
        i=b.bit_length()-1
        for j in range(dim[200,16]):
            assert rows[201,16,j,i]==((R>>j)&1)
        for j in range(dim[201,16]):
            assert rows[201,16,1000+j,i]^((t if i==j else 0))==((C>>j)&1)
    print("PASS normalized two-cell comparison on Z16[8,16]")


if __name__ == "__main__":
    import sys
    for tag in sys.argv[1:] or ["signed", "primary"]:
        if tag=="signed":
            replay()
        else:
            assert tag=="primary"
            sys.path.insert(0, str(base))
            import h30B
            primary(*h30B.comparison(30))
