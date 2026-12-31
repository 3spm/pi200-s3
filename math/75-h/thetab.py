"""Verify the mixed identity on J12[1], C12[1] and C12[2]."""
from pathlib import Path
from collections import Counter
from tempfile import TemporaryDirectory
import runpy

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
base = Path('math/75-h').resolve()


def ordinary(tmp):
    d = runpy.run_path(str(base/'compat.py'))
    run = d['original']
    def test(path, header, **kwargs):
        assert header == base/'compat.hpp'
        inc = path.parent/'betacheck.hpp'
        inc.write_text('#include <fstream>\n'
                       f'#include "{base.parent}/66-hidden19/sigma_common.hpp"\n'
                       f'#define BETA_OUT "{tmp}/beta"\n'
                       f'#include "{here}/thetab.hpp"\n'
                       'void check(const Computation& c){thetab(c);}\n')
        run.__globals__['source'] = path.parent
        assert 's.solve(true,l);' not in (path.parent/'test.cpp').read_text()
        run(path, inc, **kwargs)
    d['replay'].__globals__['original'] = test
    d['driver']['run'] = d['replay']
    d['base']['main'].__globals__['inputs'] = d['inputs']
    d['base']['main']()


def marked(tmp):
    d = runpy.run_path(str(base/'a28mixed14.py'))
    m = d['m']
    N = Counter((n,s) for n,s,i,_ in d['columns']((182,204),(11,20))[0])
    c = runpy.run_path(str(base/'compat.py'))
    change = c['change']
    shifts = [*c['base']['chi']['changes'],(201,19,2,6),(201,19,16,20),(186,14,1,3)]
    moves = []
    for n,s,u,v in shifts:
        for k in (0,1):
            t = s+2*k
            if 11 <= t <= 20:
                q = k*N[n,t]
                moves.append((n,t,u<<q,v<<q))
    write = m.ordinary.primary
    def primary(file, cells, alg, *, charts):
        cells,charts = change(cells,charts,*moves)
        write(file,cells,alg,charts=charts)
    patch = m.patch
    def extend(td):
        patch(td)
        path = td/'test.cpp'
        text = path.read_text()
        for src,dst in [
            ('s.solve(true,l);',''),
            ('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),
            ('if (h==1) p=0;','p=0;'),
            ('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);'),
            ('struct Computation {','''Row rho;
struct Computation {
    ifstream beta{BETA_OUT};
    Row read_beta(){
        int length;
        beta>>length;
        assert(beta && length>=0);
        Row r;
        for(int i=0;i<length;++i){
            Id id; beta>>id;
            assert(beta);
            r.push_back(id?ring.variable(77,id):Id(0));
        }
        normalize(r);
        return r;
    }
    void diagonal(int gap){
        auto& matrix=values[gap][0];
        for(auto it=matrix.begin();it!=matrix.end();){
            Id k=it->first;
            if(P.stable[k>>13]==P.stable[k&8191])it=matrix.erase(it);
            else ++it;
        }
        int n,s,i,m,j,a;
        while(beta>>n && n!=-1){
            beta>>s>>i>>m>>j>>a;
            Row r=read_beta();
            for(int k:{0,1}){
                int t=s+2*k;
                if(t<first_grade||t+gap>last_grade)continue;
                int x=P.index(n,t,i+k*P.nn[n][t]);
                int y=P.index(m,t+gap,j+k*P.nn[m][t+gap]);
                assert(P.stable[x]==k && P.stable[y]==k);
                assert(alg.degree[a]==P.degree(x,y) && alg.degree[a]<=stored_width(gap));
                matrix[pair_key(x,y)].emplace_back(a,r);
            }
        }
        assert(beta && n==-1);
    }'''),
            ('add(v,0);','add(v,0); rho=read_beta(); diagonal(2);'),
            ('            refine(g);','            refine(g); if(g==3)diagonal(3);')]:
            assert text.count(src) == 1
            text = text.replace(src,dst)
        path.write_text('#include <fstream>\n'+f'#define BETA_OUT "{tmp}/beta"\n'+text)
    (tmp/'a28mixed14.hpp').write_text("""
void check(const Computation& c){
    assert(!rho.empty() && c.equations.reduce(rho).empty());
    cout<<"PASS marked R through span five, h + beta + g = 0"<<endl;
}
""")
    d['run'].__globals__['here'] = tmp
    m.ordinary.primary, m.patch = primary, extend
    try:
        d['run'](stems=(182,204),grades=(11,20),widths=(15,14,12,10))
    finally:
        m.ordinary.primary, m.patch = write, patch


if __name__ == '__main__':
    with TemporaryDirectory() as td:
        tmp = Path(td)
        ordinary(tmp)
        marked(tmp)
