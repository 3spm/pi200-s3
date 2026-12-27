"""Check the stable d3 and d4 at S(195,36) without chart entries."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Use assertions")

here=Path(__file__).resolve().parent
from high_driver import run, tables
from high_driver import here as driver
res=driver.parents[1]/'data/resolutions'
sys.path.insert(0,str(res/'thirdpage'))
from kappa import Algebra, Product, Resolution

stems=(158,198)
grades=(24,38)
widths=(18,17,15,11)

def primary(f,S):
    def ok(n,s):
        return stems[0]<=n<=stems[1] and grades[0]<=s<=grades[1]
    cells=[(n,s,len(row)) for (n,s),row in S.rows.items() if ok(n,s) and row]
    print(len(cells),file=f)
    for row in cells:
        print(*row,file=f)
    edges=[]
    for (m,t,j),d in S.d.items():
        if ok(m,t):
            for (n,s,i),h in d.items():
                if ok(n,s) and m+1-n<=21:
                    assert t==s+1 and m>=n
                    edges.append((n,s,i,m,j,h))
    print(len(edges),file=f)
    for edge in edges:
        print(*edge,file=f)
    print(-1,-1,file=f)

def products(S):
    p=Product.__new__(Product)
    p.S=p.M=S
    p.A=Algebra(21)
    assert len(S.rows[20,4])==1
    assert all(not S.rows[19,s] for s in (6,7,8))
    assert all(not S.rows[21,s] for s in (1,2))
    for n,s,columns in [(176,28,[17,2,4,16,0,0]),(175,32,[1,2,4,8,0])]:
        assert [p.multiply(n,s,1<<i,20,4) for i in range(len(S.rows[n,s]))]==columns
    assert [p.multiply(194,35,1<<i,1,1) for i in range(len(S.rows[194,35]))]==[16,0]
    def ids(file):
        return {(n,s,x):i for n,s,i,_,x in
                (map(int,L.split()) for L in (res/file).read_text().splitlines())
                if (n,s) in ((196,32),(195,36),(194,35))}
    assert ids('lin38.ids')==ids('lin45.ids')

def main():
    S=Resolution(res/'lin38.res')
    with TemporaryDirectory() as d:
        path=Path(d)/'stable'
        with path.open('w') as f:
            tables(f,Algebra(22))
            primary(f,S)
        run(path,here/'stable.hpp',stems=stems,grades=grades,widths=widths)
    products(S)
    print('PASS stable d4 S(196,32)[1] = 16 mod <4,17> by multiplication by g')

if __name__=='__main__':
    main()
