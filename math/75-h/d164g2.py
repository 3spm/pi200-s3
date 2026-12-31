"""Fourth obstructions compared by the filtration-four class in stem 44."""
from pathlib import Path
import runpy
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent


def signed():
    low = runpy.run_path(str(here.parent / '73-doubles/low.py'))
    run = low['base']['run']

    def check(src, original, **kw):
        assert original.name == 'low.hpp'
        run(src, here / 'd164g2.hpp', **kw)

    low['base']['run'] = check
    low['main']()


def products(directory):
    path = here.parent / '60-products15/verify.py'
    code = path.read_text().split('    assert nonzero ==')[0]
    for old, new in [('limit = 84','limit = 48'), ('if N == 200:', 'if False:')]:
        assert code.count(old)==1
        code=code.replace(old,new)
    ns = {'__file__':str(path)}
    exec(compile(code+'    return sorted(nonzero)\n',str(path),'exec'),ns)
    chart = ns['load_s0']()
    assert [(i,b['l']) for i,b in enumerate(chart['bullets'])
            if (round(b['x']),round(b['y']))==(44,4)]==[(241,9000)]
    groups = ns['groups']
    for s in range(1,20):
        for n,j,row in ns['read'](directory,s):
            assert j==len(groups[n,s])
            groups[n,s].append((n,s,j))
            ns['raw'][n,s,j]=row
    cases = {(156,11):{2:296}, (157,11):{4:14}, (157,13):{},
             (155,15):{16:8}, (156,15):{4:2}}
    tests = [(n+44,s+4,-1,{(n,s)}) for n,s in cases]
    values = {}
    for (n,s,i),(m,t,j),v in ns['test_products'](tests):
        assert v==1 and (m,t)==(n+44,s+4)
        u=(n,s,1<<i)
        values[u]=values.get(u,0)^(1<<j)
    for (n,s),table in cases.items():
        assert groups[n,s] and groups[n+44,s+4]
        for i in table:
            assert groups[n,s][i.bit_length()-1]==(n,s,i.bit_length()-1)
        for _,_,i in groups[n,s]:
            key=(n,s,1<<i)
            if (n,s) in ((157,13),(155,15)) or 1<<i in table:
                assert values.get(key,0)==table.get(1<<i,0)
    print('PASS stable label 241 and all specified primary product columns')


if __name__=='__main__':
    if len(sys.argv)==1:
        signed()
    else:
        products(Path(sys.argv[1]))
