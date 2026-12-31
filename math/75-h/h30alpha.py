"""The two Moore products and the two projective representatives."""
from pathlib import Path
from tempfile import TemporaryDirectory

from h30B import comparison
import h30sigma as common

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

math = Path.cwd()/'math'
here = Path(__file__).resolve().parent


def main():
    dim, rows = comparison()
    for n, s, masks in ((201, 30, {4: 4, 16: 64}),
                        (186, 27, {2: 8}),
                        (201, 18, {1: 17, 4: 24, 8: 16, 16: 0, 32: 0})):
        for b, mask in masks.items():
            assert b < 1 << dim[n, s]
            assert mask < 1 << dim[n-1, s]
            for k in range(dim[n-1, s]):
                assert rows[n, s, k, b.bit_length()-1] == (mask >> k) & 1
    with TemporaryDirectory() as td:
        header = Path(td)/'check.hpp'
        code = (here/'h30r26.hpp').read_text()
        code += (here/'h30alpha.hpp').read_text()
        code += (here/'cp1916.hpp').read_text()
        code += (here/'rp22.hpp').read_text()
        code += 'void check(const Computation& c){h30r26::run(c);h30alpha::run(c);cp1916::run(c);rp22::run(c);}\n'
        header.write_text(code.replace('../66-hidden19/', str(math/'66-hidden19')+'/'))
        common.main(header)


if __name__ == '__main__':
    main()
