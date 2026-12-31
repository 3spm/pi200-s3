"""Stable terminal obstruction of the partial nu product."""
from pathlib import Path
from tempfile import TemporaryDirectory
import eta25

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here=Path(__file__).resolve().parent
math=here.parent

def main():
    e=eta25.e
    e.load=eta25.lower
    e.stems=(165,205)
    e.grades=(16,36)
    e.widths=tuple(range(19,4,-1))
    with TemporaryDirectory() as td:
        tmp=Path(td)
        driver=math/'41-incoming37/high_driver.py'
        namespace={'__file__':str(driver)}
        src=driver.read_text()
        assert src.count('12 if extended')==1
        exec(compile(src.replace('12 if extended','15 if extended'),str(driver),'exec'),namespace)
        e.st.run=namespace['run']
        eta25.prepare(tmp)
        cpp=tmp/'test.cpp'
        text=cpp.read_text()
        change=(here/'nuinject.hpp').read_text()
        assert text.count('s.solve(false,v);')==1
        cpp.write_text(text.replace('s.solve(false,v);','s.solve(false,v);'+change))
        e.run(here/'nuend.hpp')

if __name__=='__main__':main()
