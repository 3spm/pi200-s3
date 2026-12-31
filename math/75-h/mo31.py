"""Testing the early shifted eta of the normalized Moore comparison."""
from pathlib import Path
import sys,subprocess
from tempfile import TemporaryDirectory
base=Path.cwd()/'math'/'75-h'
sys.path.insert(0,str(base))
from c18comp import v23,upper,j34
if not __debug__:raise RuntimeError("Keep assertions enabled.")
here=Path(__file__).resolve().parent

def primary(t):
    src,alg,out=(t/v for v in ('res','alg','data'))
    upper.resolution(src)
    v23.table(alg,12)
    cc=j34.comparison().replace("ceilingN=200; ceilingS=34","ceilingN=203; ceilingS=31")
    txt=r"""
    auto zero=[](vector<I> labels){
        auto& w=B.W;
        for(I k:labels)w.bit(k);
        while(w.b4[0]){
            auto p=w.top();assert(p&&B.piv.at(p));
            auto row=B.get(B.piv[p]);
            for(I j=1;j<=*row;++j)w.bit(row[j]);
        }
    };
    assert(qloc[30][200].size()==7&&loc[30][200].size()==7&&loc[30][199].size()==5);
    for(int y:qloc[30][200])if(Q[y].i==1){
        auto& r=Q[y];
        for(int z:loc[30][200])zero({r.ptr[0]+G[z].i});
        zero({r.ptr[1],r.ptr[1]+1});zero({r.ptr[1]+4});
    }
    for(int y:qloc[30][199])for(int u:{0,1,4})zero({Q[y].ptr[0]+u});
    cout<<"PASS the Moore comparison at 30 misses top T29[2] and the entire bottom"<<endl;
"""
    assert cc.count('    dump(argv[4]);')==1
    cc=cc.replace('    dump(argv[4]);',txt)
    subprocess.run([v23.build(cc,t),alg,src,upper.comparison.data/'lin38.res',out,'1'],check=True)


def low():
    import hmoore19 as h
    with TemporaryDirectory()as td:
        old=h.here
        h.here=Path(td)
        (h.here/'hmoore19.hpp').write_text((here/'mo31low.hpp').read_text())
        h.signed(h.here)
        h.here=old

def mix():
    import fz21 as f
    with TemporaryDirectory()as td:
        w=Path(td)/'mix.hpp'
        w.write_text((here/'mo31mix.hpp').read_text().replace('"fz20.hpp"','"'+str(base/'fz20.hpp')+'"'))
        f.run(w,f.columns,(186,207),(17,31),(16,15,13,11,9,7,6,5,4,3,2))


def high():
    import a32eta20 as old
    with TemporaryDirectory()as td:
        root=Path(td)
        h=(base/'a32eta20.hpp').read_text()
        key='void check(const Computation& c) {'
        assert h.count(key)==1
        h=h.replace(key,'void check_eta_original(const Computation& c) {')
        h+='\n'+(base/'etaoutput.hpp').read_text()
        h+='\n'+(here/'mo31high.hpp').read_text().replace('../66-hidden19/',str(base.parent/'66-hidden19')+'/')
        h+='''
void check(const Computation& c) {
    check_eta_original(c);
    assert(ETA_PHASE==2);
    etaoutput::run(c);
    check_mo31(c);
}
'''
        (root/'a32eta20.hpp').write_text(h)
        old.here=root
        old.e.stems=(165,205)
        old.e.grades=(17,36)
        old.e.widths=(19,18,16,14,12,10,8,7,6,5,4,3)
        old.e.moore.changes=[(195,23,0,4),(195,24,1,2),(195,25,2,3),(195,20,0,2)]
        old.run(2)


if __name__=='__main__':
    checks=set(sys.argv[1:]) or {'primary','low','mix','high'}
    if not checks<={'primary','low','mix','high'}:raise SystemExit("Unknown check")
    if 'primary' in checks:
        with TemporaryDirectory()as td:primary(Path(td))
    if 'low' in checks:low()
    if 'mix' in checks:mix()
    # The span-three and span-five equations used below are checked by etaoutput.py.
    if 'high' in checks:high()
