"""Compare the cone of (2,eta) with the common Moore placement and marked R."""
from collections import Counter
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
base = Path('math/75-h').resolve()


def ordinary(tmp):
    d = runpy.run_path(str(base/'compat.py'))
    run = d['original']
    def test(path, header, **kwargs):
        assert header == base/'compat.hpp'
        # Use the same diagram and consistency checks as m38.py.
        inc = tmp/'joint.hpp'
        old = (base/'m38.hpp').read_text()
        assert old.count('void check(') == 1
        inc.write_text('#include <fstream>\n' +
                       old.replace('void check(', 'void check_m38(')
                          .replace('"compat.hpp"', f'"{base}/compat.hpp"') +
                       f'\n#define THETA_OUT "{tmp}/k2p"\n'
                       f'#include "{here}/thetak.hpp"\n')
        run.__globals__['source'] = path.parent
        assert 's.solve(true,l);' not in (path.parent/'test.cpp').read_text()
        run(path, inc, **kwargs)
    d['replay'].__globals__['original'] = test
    d['driver']['run'] = d['replay']
    d['base']['main'].__globals__['inputs'] = d['inputs']
    d['base']['main']()


def marked(tmp):
    # Same primary triangular matrix as a28mixed14.py. A target cell
    # in grade s goes into the second block at s+2.
    d = runpy.run_path(str(base/'a28mixed14.py'))
    m = d['m']
    N = Counter((n,s) for n,s,i,_ in d['columns']((182,204),(11,20))[0])
    assert [d['F'][185,12,j,1] for j in range(2)] == [1,0]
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
            ('add(v,0);','''for(auto it=v.begin();it!=v.end();){
                Id k=it->first;
                if(P.stable[k>>13]==P.stable[k&8191])it=v.erase(it);
                else ++it;
            }
            add(v,0);
            ifstream data(THETA_OUT);
            auto read=[&](){
                Row r;
                int count;
                data>>count;
                for(int i=0;i<count;i++){
                    Id k;
                    data>>k;
                    r.push_back(ring.variable(77,k));
                }
                assert(data);
                normalize(r);
                return r;
            };
            wanted=read();u=read();
            int n,s,i,m,j,a;
            while(data>>n>>s>>i>>m>>j>>a){
                Row r=read();
                for(int k:{0,1}){
                    int t=s+2*k;
                    if(t<first_grade || t+2>last_grade)continue;
                    int x=P.index(n,t,i+k*P.nn[n][t]);
                    int y=P.index(m,t+2,j+k*P.nn[m][t+2]);
                    assert(P.stable[x]==k && P.stable[y]==k);
                    assert(alg.degree[a]==P.degree(x,y) && alg.degree[a]<=keep_width);
                    values[2][0][pair_key(x,y)].emplace_back(a,r);
                }
            }
            assert(data.eof());''')]:
            assert text.count(src) == 1
            text = text.replace(src,dst)
        text = text.replace('struct Computation {','Row wanted,u;\nstruct Computation {')
        path.write_text('#include <fstream>\n'+f'#define THETA_OUT "{tmp}/k2p"\n'+text)
    (tmp/'a28mixed14.hpp').write_text("""
void check(const Computation& c){
    assert(!wanted.empty() && c.equations.reduce(wanted).empty());
    const int x=P.index(185,12,1);
    assert(P.nn[184][12]==2);
    for(int k:{1,4}){
        int y=P.index(184,15,P.nn[184][15]+k);
        assert(P.stable[y]==1 && order.height[x][y]<=1);
        assert(c.equations.reduce(c.scalar(x,y))==(k==4?c.equations.reduce(u):Row{}));
        for(int z:P.group[185][13])assert(!order.height[z][y]);
        for(int z:P.group[184][14])assert(!order.height[z][y]);
        for(int z:P.group[185][14])assert(!order.height[z][y]);
        for(int z:P.group[185][12])if(P.stable[z])assert(!order.height[z][y]);
    }
    cout<<"PASS marked R, q=0, hidden coordinates 0 and u"<<endl;
}
""")
    d['run'].__globals__['here'] = tmp
    m.ordinary.primary, m.patch = primary, extend
    try:
        d['run'](stems=(182,204),grades=(11,20),widths=(15,14,12))
    finally:
        m.ordinary.primary, m.patch = write, patch


if __name__ == '__main__':
    with TemporaryDirectory() as td:
        tmp = Path(td)
        ordinary(tmp)
        marked(tmp)
