"""An anchored two-block test for the left Hopf product from degree 199."""
import inspect
from pathlib import Path
import c20term as c

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def build():
    # Retain the two ordinary blocks and their comparison. The two
    # copies of the ordinary differential have the same anchored
    # second entries, as in c20term.
    changes = {
        'cp.lo,cp.a,cp.b=180,14,27': 'cp.lo,cp.hi,cp.a,cp.b=182,202,15,36',
        'enumerate([cp.jcode,cp.fcode])': 'enumerate([cp.jcode])',
        'cp.v23.build(prog(),tmp)': 'cp.v23.build(prog().replace("top=202, grade=27","top=202, grade=36"),tmp)',
        'for c in [0,1]:': 'for c in [0]:',
        'def readchunks(tmp,c):': 'def readchunks(tmp,c):\n if c:return',
        '  emit(tmp,1,(165,205),(16,36))': '',
        '  d=dict(t.__dict__': """  src=src.replace('blk=[A,B,S]', 'blk=[A,B,{}]').replace('b<=33','b<=34')
  d=dict(t.__dict__""",
        "inc=here/'c20term.hpp'": "inc=here/'j27.hpp'",
    }
    s='\n'.join(inspect.getsource(f) for f in
                (c.generate, c.readchunks, c.addrows, c.run))
    for key, value in changes.items():
        assert s.count(key) == (2 if key.startswith('for c') else 1)
        s=s.replace(key, value)
    d=dict(c.__dict__,here=Path(__file__).resolve().parent)
    exec(s,d)
    d['run']('jlate',(184,203),(23,34),(16,15,13,11,9,7,5))


if __name__ == '__main__':
    build()
