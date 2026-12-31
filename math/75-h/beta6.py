"""Compare the stable eta coefficient beta with a sixth differential."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

def chart():
    import runpy
    lib=runpy.run_path('math/75-h/kappa.py')
    bullets,chart,degree,mask,product=(lib[k] for k in ('bullets','chart','degree','mask','product'))
    d0=(14,4)
    for n,s,ids in [(199,21,range(13298,13302)),(198,27,range(14206,14209))]:
        assert [i for i in range(len(bullets)) if degree(i)==(n,s)]==list(ids)
    def check(i,n,s,f,j):
        assert degree(i)==(n,s)
        value=product(i,f)
        if not j:assert not value
        else:
            assert degree(j)==(n+f[0],s+f[1]) and value==mask(bullets[j]['b'])
    check(13301,199,21,(1,1),13621)
    for i in (13298,13299,13300):check(i,199,21,(1,1),0)
    for i,n,s,j in [(13301,199,21,16982),(16982,213,25,21819),
                    (14207,198,27,18218),(18218,212,31,23628)]:
        check(i,n,s,d0,j)
    for i in (135,21819):assert bullets[i]['l']==9000
    assert degree(135)==(28,8)
    assert bullets[23628]['l']==7 and bullets[23628]['d'] is None
    for i,j,r in [(13840,14206,3),(14208,14435,2)]:
        assert {'i':i,'j':[j],'r':r} in chart['diffs']
    print('PASS chart identifications and kappa-squared products',flush=True)

def main():
    if not __debug__:raise RuntimeError('Keep assertions enabled')
    sys.path.insert(0,str(Path.cwd()/'math/75-h'))
    chart()
    import a32eta20 as old
    here=Path(__file__).resolve().parent
    with TemporaryDirectory() as td:
        root=Path(td)
        h=(old.here/'a32eta20.hpp').read_text()
        key='void check(const Computation& c) {'
        assert h.count(key)==1
        h=h.replace(key,'void check_eta_original(const Computation& c) {')
        h+='\n'+(here/'beta6.hpp').read_text()
        h+="""
void check(const Computation& c) {
    check_eta_original(c);
    if (ETA_PHASE==2)beta6::run(c);
}
"""
        (root/'a32eta20.hpp').write_text(h)
        old.here=root
        old.main()
if __name__=='__main__':main()
