"""Sigma on the degree-194 lift through the obstruction at 34."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
base=Path.cwd()/'math'
sys.path.insert(0,str(base/'75-h'))
import h30sigma as S
from hopf_pair import check

def main():
    with TemporaryDirectory() as td:
        t=Path(td)
        assert check(4)==[(3,0,2,0),(3,1,2,0)]
        terms=check(8)
        (t/'cross_terms.hpp').write_text(
            'constexpr int cross_terms[][4]={\n'
            +''.join('    {'+','.join(map(str,q))+'},\n' for q in terms)
            +'};\n')
        (t/'sigcross.hpp').write_text((here/'sigcross.hpp').read_text()
                             .replace('"sigma_common.hpp"','"'+str(base/'66-hidden19/sigma_common.hpp')+'"'))
        for name in ('lowcs.hpp','eta-in.hpp','nuseed.hpp','nurows.hpp','eta-global.hpp','n21-in.hpp','n21-out.hpp','n19-in.hpp'):
            (t/name).write_bytes((here/name).read_bytes())
        inputs=S.inputs
        widths=S.widths
        def changed():
            cols,chart=inputs()
            data=S.setup['change'](cols,chart,(196,28,4,12))
            assert S.setup['change'](*data,(196,28,4,12))==(cols,chart)
            return data
        S.inputs=changed
        S.widths=widths[:11]
        try:
            S.main(t/'sigcross.hpp')
        finally:
            S.inputs=inputs
            S.widths=widths

if __name__=='__main__':main()
