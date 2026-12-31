"""Check the double and the remaining line at grade 26 in stem 213."""
from tempfile import TemporaryDirectory
from pathlib import Path
import g212 as g

if not __debug__:
    raise RuntimeError('Keep assertions enabled.')

def run():
    d=g.load_s0()
    def loc(i):
        b=d['bullets'][i]
        return round(b['x']),round(b['y'])
    assert loc(17172)==(213,26) and loc(17755)==(212,29)
    assert {'i':17172,'r':3,'j':[17755]} in d['diffs']
    print('PASS chart third differential from 26',flush=True)
    e=g.base.e
    e.load=g.load
    e.stems=(174,216)
    e.grades=(23,38)
    e.widths=tuple(range(19,7,-1))
    with TemporaryDirectory() as td:
        tmp=Path(td)
        g.base.source(tmp)
        e.st.run.__globals__['source']=tmp
        e.run(g.here/'g212double.hpp')

if __name__=='__main__':run()
