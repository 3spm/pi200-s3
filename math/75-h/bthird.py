"""Express B by a single span-three operation in a stable window."""
from pathlib import Path
from tempfile import TemporaryDirectory
from ninth_symmetry import estables as e, prepare
from eta25 import lower

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")
here=Path(__file__).resolve().parent

def main():
    with TemporaryDirectory() as td:
        tmp=Path(td)
        prepare(tmp)
        # Only use an equation or coordinate if its intermediate cells
        # are in the rectangle available at its left endpoint.
        p=tmp/'tower.hpp'
        text=p.read_text()
        token='group[m][s+g]) visit(x,y);'
        assert text.count(token)==1
        text=text.replace(token,'''group[m][s+g])
                        if (m+(g-1)/2 <= (s>=16?205:198)) visit(x,y);''')
        p.write_text(text)
        e.load=lower
        e.stems=(168,205)
        e.grades=(13,28)
        e.widths=(19,18,17,16,15,14,13,12)
        e.moore.changes=e.moore.changes+[(195,20,0,2)]
        (tmp/'sigma_common.hpp').write_text(
            (here.parent/'66-hidden19/sigma_common.hpp').read_text())
        prev=(here/'gauge19.hpp').read_text()
        key='void check(const Computation& c)'
        assert prev.count(key)==1
        code='#define GAUGE_STABLE\n'+prev.replace(key,'void fourth(const Computation& c)')
        code+='\n'+(here/'bthird.hpp').read_text()
        (tmp/'bthird.hpp').write_text(code)
        e.run(tmp/'bthird.hpp')

if __name__=='__main__':main()
