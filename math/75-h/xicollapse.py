"""Two signed windows for the eta extension and the terminal double."""
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory
here=Path(__file__).resolve().parent
base=Path('math/75-h').resolve()
if not __debug__:
    raise RuntimeError("Keep assertions enabled")
hdr=f'#include "{base.parent}/66-hidden19/sigma_common.hpp"\n#include "{here}/xicollapse.hpp"\n'
def early():
    d=runpy.run_path(str(base/'compat.py'))
    run=d['original']
    def test(path,header,**kwargs):
        assert header==base/'compat.hpp'
        inc=path.parent/'xc.hpp'
        r=(base/'rank38.hpp').read_text()
        t='const List btm=join({Z(18,128)},group(201,19,23));'
        assert r.count(t)==1
        r=r.replace(t,'const List btm=join({Z(18,4),Z(18,8),Z(18,128)},group(201,19,23));')
        t='test(btm,j,{Z(19,8),Z(19,16)});'
        assert r.count(t)==1
        r=r.replace(t,'assert(value({Z(18,4),Z(18,8)},j)==z); List reduced=btm;erase(reduced,Z(18,4));erase(reduced,Z(18,8));test(reduced,j,{Z(19,8),Z(19,16)});')
        q=(base/'q38low.hpp').read_text()
        before='List I{Z(18,128)};'
        after='for(int i:I)assert(test({i},R)=='
        assert q.count(before)==q.count(after)==1
        q=q.replace(before,'List I{Z(18,4),Z(18,8),Z(18,128)};')
        q=q.replace(after,'assert(test({Z(18,4),Z(18,8)},R).empty());erase(I,Z(18,4));erase(I,Z(18,8));'+after)
        add=f'#include "{here}/t27short.hpp"\n#include "{base.parent}/54-grade23/nu8.hpp"\n#include "{base.parent}/54-grade23/nu32.hpp"\n#define XD_EARLY\n#include "{here}/xd38.hpp"\n'
        inc.write_text(hdr+f'#include "{base}/a28value13.hpp"\n#include "{base}/er18.hpp"\n#include "{base.parent}/54-grade23/nu6.hpp"\n'
          +add+q+r+'\nvoid check(const Computation& c){er18(c);check_nu6(c);xicollapse::early(c);rank38(c);q38::low(c);check_nu8(c);check_nu32(c);xd38::early38(c);t27short::check(c); }\n')
        run.__globals__['source']=path.parent
        assert 's.solve(true,l);' not in (path.parent/'test.cpp').read_text()
        run(path,inc,**kwargs)
    d['replay'].__globals__['original']=test
    d['driver']['run']=d['replay']
    d['base']['main'].__globals__['inputs']=d['inputs']
    d['base']['main']()
def late():
    with TemporaryDirectory() as td:
        inc=Path(td)/'xc.hpp'
        inc.write_text(hdr+f'#include "{here}/xd38.hpp"\n'+'void check(const Computation& c){xicollapse::late(c);xd38::late38(c);}\n')
        runpy.run_path(str(base/'h30sigma.py'))['main'](inc)
def primary():
    sys.path.insert(0,str(base))
    import h30B
    dim,rows=h30B.comparison(30)
    for j in range(dim[199,13]):
        assert rows[200,13,j,1]^rows[200,13,j,2]==int(j==2)
    print('PASS R X13[6] = Y13[4]')
if __name__=='__main__':
    import subprocess
    if len(sys.argv)==1:
        for name in ['early','late','primary']:
            subprocess.run([sys.executable,'-B',__file__,name],check=True)
    else:
        name=sys.argv.pop()
        {'early':early,'late':late,'primary':primary}[name]()
