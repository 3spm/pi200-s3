"""One ordinary placement, two calibrations, and the marked test on the double at 21."""
from collections import Counter
from pathlib import Path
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
        inc = path.parent/'ercheck.hpp'
        old = (base/'m38.hpp').read_text()
        cone = (base/'thetak.hpp').read_text()
        assert old.count('void check(') == cone.count('void check(') == 1
        inc.write_text('#include <fstream>\n' +
                       old.replace('void check(', 'void check_m38(')
                          .replace('"compat.hpp"', f'"{base}/compat.hpp"') +
                       f'\n#define THETA_OUT "{tmp}/k2p"\n' +
                       cone.replace('void check(', 'void check_cone(') +
                       f'\n#define BETA_OUT "{tmp}/beta"\n'
                       f'#define ER_OUT "{tmp}/pure"\n'
                       f'#define ER_EDGES "{tmp}/edges"\n'
                       f'#include "{here}/thetab.hpp"\n'
                       f'#include "{here}/erinput.hpp"\n'
                       f'#include "{here}/pureconnect.hpp"\n'
                       f'#include "{here}/erexport.hpp"\n'
                       'void check(const Computation& c){\n'
                       '    check_cone(c);thetab(c);erinput(c);pureconnect(c);erexport(c);\n'
                       '}\n')
        run.__globals__['source'] = path.parent
        assert 's.solve(true,l);' not in (path.parent/'test.cpp').read_text()
        run(path, inc, **kwargs)
    d['replay'].__globals__['original'] = test
    d['driver']['run'] = d['replay']
    d['base']['main'].__globals__['inputs'] = d['inputs']
    d['base']['main']()


def calibrate(tmp):
    for name in ('thetak.py', 'thetab.py'):
        runpy.run_path(str(base/name))['marked'](tmp)


def marked(tmp):
    """Read the diagonal blocks in exactly the placement used by pureconnect."""
    d = runpy.run_path(str(base/'a28mixed14.py'))
    m = d['m']
    c = runpy.run_path(str(base/'compat.py'))
    change = c['change']
    shifts = [*c['base']['chi']['changes'], (201,19,2,6), (201,19,16,20), (186,14,1,3)]
    rotated, chart = c['inputs']()
    raw, _ = change(rotated, chart, *reversed(shifts))
    stems, grades = (192,204), (14,24)
    widths = (11,10,8,6,5,4,3,2,1)
    def columns(stems, grades):
        (lo,hi),(a,b) = stems,grades
        def pure(k):
            return [(n,s+k,i,[(e,j,u) for e,j,u in r if e<=21 and n+1-e>=lo and s+k>a])
                    for n,s,i,r in raw if lo<=n<=hi and a<=s+k<=b]
        return pure(0), pure(2)
    N = Counter((n,s) for n,s,i,_ in columns(stems,grades)[0])
    moves = []
    for n,s,u,v in shifts:
        for k in (0,1):
            t = s+2*k
            if stems[0]<=n<=stems[1] and grades[0]<=t<=grades[1]:
                q = k*N[n,t]
                moves.append((n,t,u<<q,v<<q))
    write = m.ordinary.primary
    def primary(file, cells, alg, *, charts):
        cells,charts = change(cells,charts,*moves)
        assert len(cells)==1255
        original = {(n,s,i):v for n,s,i,v in rotated}
        # Check the primary coordinates against the full ordinary window.
        for n,s,i,col in cells:
            k = int(i>=N[n,s])
            old = original[n,s-2*k,i-k*N[n,s]]
            assert col == [[e,j+k*N[n+1-e,s-1],u] for e,j,u in old
                           if s>grades[0] and e<=21 and n+1-e>=stems[0]]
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
            ifstream data(ER_OUT);
            int n,s,i,m,t,j,a,count;
            while(data>>n>>s>>i>>m>>t>>j>>a>>count){
                Row r;
                for(int z=0;z<count;z++){
                    Id k;data>>k;r.push_back(ring.variable(77,k));
                }
                assert(data && count>0);
                normalize(r);
                int g=t-s;
                assert(2<=g&&g<=max_gap&&m+1-n<=stored_width(g));
                for(int k:{0,1}){
                    int b=s+2*k,e=t+2*k;
                    if(b<first_grade||e>last_grade)continue;
                    int x=P.index(n,b,i+k*P.nn[n][b]);
                    int y=P.index(m,e,j+k*P.nn[m][e]);
                    assert(P.stable[x]==k&&P.stable[y]==k);
                    assert(alg.degree[a]==P.degree(x,y));
                    values[g][0][pair_key(x,y)].emplace_back(a,r);
                }
            }
            assert(data.eof());
            ifstream edges(ER_EDGES);
            while(edges>>n>>s>>i>>m>>t>>j){
                for(int k:{0,1}){
                    int b=s+2*k,e=t+2*k;
                    if(b<first_grade||e>last_grade)continue;
                    int x=P.index(n,b,i+k*P.nn[n][b]);
                    int y=P.index(m,e,j+k*P.nn[m][e]);
                    assert(P.stable[x]==k&&P.stable[y]==k);
                    order.retained.insert(pair_key(x,y));
                }
            }
            assert(edges.eof()&&!order.retained.empty());'''),
            ('if (h>=3 || (p && h!=2)) return;',
             'if (P.stable[x]==P.stable[y]||h>=3 || (p && h!=2)) return;'),
            ('if (order.height[x][y]>=4) return;',
             'if (P.stable[x]==P.stable[y]||order.height[x][y]>=4) return;'),
            ('if (g==3 && !p) spherical();',''),
            ('if (!keep(x,y)) return;', 'if (P.stable[x]==P.stable[y]||!keep(x,y)) return;')]:
            assert text.count(src)==1
            text = text.replace(src,dst)
        path.write_text('#include <fstream>\n#include <set>\n' +
                        f'#define ER_OUT "{tmp}/pure"\n#define ER_EDGES "{tmp}/edges"\n'+text)
        path = td/'secondary.hpp'
        text = path.read_text()
        assert text.count('struct Order {')==text.count('if (d>width || values.count(')==1
        path.write_text(text.replace('struct Order {','struct Order {\n    std::set<Id> retained;')
                       .replace('if (d>width || values.count(',
                                'if (retained.count(pair_key(x,y)) || d>width || values.count('))
    (tmp/'a28mixed14.hpp').write_text(f'#include "{here}/erjoint.hpp"\n')
    d['run'].__globals__.update(here=tmp,columns=columns)
    m.ordinary.primary, m.patch = primary, extend
    try:
        d['run'](stems=stems,grades=grades,widths=widths)
    finally:
        m.ordinary.primary, m.patch = write, patch


if __name__=='__main__':
    with TemporaryDirectory() as td:
        tmp = Path(td)
        ordinary(tmp)
        calibrate(tmp)
        marked(tmp)
