"""Primary stabilization and the composite of stabilization with H."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/'60-targets15'))
import upper


def comparison():
    # Reuse the generic chain-map equations in the Baer comparison.
    # Delete the Moore-specific rows. Use the stable sphere resolution
    # and the offset (3,0) or (5,1). No gauge rows are used.
    source = (upper.comparison.data/'baer/compare.cc').read_text()
    text = source[:source.index('#include "edge.inc"')]
    text = text.replace('int ceilingN,ceilingS;', 'int ceilingN,ceilingS,K,N;')
    text = text.replace('d+4>=ceilingN&&b+1>=ceilingS', 'd+N>=ceilingN&&b+K>=ceilingS')
    text = text.replace('n+=4;s++;', 'n+=N;s+=K;')
    text = text[:text.index('void gauge(')] + text[text.index('void labels('):]
    start, end = text.index(' reserveEdge();'),text.index(' B.init(')
    text = text[:start] + ' forbidden.resize(variables);\n' + text[end:]
    start, end = text.index(' auto x=Q[0];'),text.index('vector<V> rowsC')
    text = text[:start] + '}\n' + text[end:]
    text = text.replace('x.n-d<4', 'x.n-d<3').replace('n<4||x.s<2', 'n<3||x.s<1')
    text = text.replace('z.n+z.s-2', 'z.n+z.s-K').replace('p.n+p.s-2', 'p.n+p.s-K')
    text = text.replace('n+x.s-3', 'n+x.s-1-K')
    return text + r"""
int main(int argc, char** argv) {
    assert(argc==6);
    K=atoi(argv[5]); N=3+2*K;
    algebra(argv[1]); load(argv[2]);
    ceilingN=200; ceilingS=34; mode=6; eager=0; capblocks=100;
    assert(rightN>=ceilingN && high>=ceilingS && M==12);
    basis(); input(argv[3]); labels();
    auto& x=Q[0]; assert(x.n==N && x.s==K);
    assert(loc[K][N-K].size()==1 && dim[K]==1);
    for(int e=0;e<M && N-e>=3;e++)for(int j:loc[K][N-e]){
        auto& v=G[j];
        FOREACH(a,allowed(e,v.n))
            B.feed({x.ptr[e]+dim[e]*v.i+ctz(a)},e==K);
    }
    for(int i:ordered)for(int d=1;d<=M;++d)feed(i,d);
    dump(argv[4]);
}
"""


def main():
    with TemporaryDirectory() as td:
        src,alg,cc,exe,out = (Path(td)/n for n in ('res','alg','main.cc','check','out'))
        cc.write_text(comparison())
        upper.resolution(src)
        upper.comparison.powers(alg,upper.Algebra(12))
        root = upper.comparison.data
        subprocess.run(['c++','-std=c++17','-O3','-I',root/'baer',cc,'-o',exe],check=True)
        subprocess.run([exe,alg,src,root/'lin38.res',out,'0'],check=True)
        cells = upper.comparison.read(out)
        assert all(cells[199,29,4,i]==0 for i in [0,1,3])
        print('PASS stabilization Y29 to S(196,29) bit 16 vanishes on 1,2,8')
        subprocess.run([exe,alg,src,root/'lin38.res',out,'1'],check=True)
        cells = upper.comparison.read(out)
        assert [cells[200,34,i,1]^cells[200,34,i,2] for i in range(4)] == [0,0,1,0]
        print('PASS stable H of X34[6] is 4 modulo 16')


if __name__ == '__main__':
    main()
