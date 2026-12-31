"""Check the relative eta and eta-square tests in one stable diagram."""
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter, defaultdict
import sys
from ninth_symmetry import estables as e, prepare

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'32-prime2-dec26-cut37-lemmas'))
from verify_cut37 import load_s0
base=e.load

def lower():
    S=base()
    dim=Counter((round(b['x']),round(b['y'])) for b in load_s0()['bullets'])
    assert [dim[n,16] for n in range(199,206)]==[5,7,6,4,4,8,4]
    for n in range(199,206):
        assert not S.rows[n,16]
        for j in range(dim[n,16]):
            g=n,16,j
            S.rows[n,16].append(g)
            S.d[g]={}
    A=e.st.Algebra(22)
    for n in range(199,206):
        for g in S.rows[n,17]:
            assert all(s==16 and j<len(S.rows[m,s]) for m,s,j in S.d[g])
        for g in S.rows[n,18]:
            v=defaultdict(int)
            for z,a in S.d[g].items():
                for h,b in S.d[z].items():
                    if n+2-h[0]<=22:
                        v[h]^=A.mulvec(a,b,n+1-z[0],z[0]+1-h[0])
            assert not any(v.values())
    print("PASS earlier dimensions and primary square",flush=True)
    return S

def main():
    e.load=lower
    e.stems=(165,205)
    e.grades=(16,36)
    e.widths=tuple(range(19,7,-1))
    with TemporaryDirectory() as td:
        tmp=Path(td)
        prepare(tmp)
        p=tmp/'eta25.hpp'
        data=(here/p.name).read_text()
        header=here.parent/'66-hidden19'/'sigma_common.hpp'
        assert header.is_file()
        p.write_text(data.replace('../66-hidden19/sigma_common.hpp',str(header)))
        e.run(p)

if __name__=='__main__':main()
