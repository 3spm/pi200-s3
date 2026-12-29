"""Check the early Hopf preimage and its stable reduction."""
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy
import subprocess
import v23

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
math = here.parent

def primary(tmp):
    src,alg,out = [tmp/n for n in ('res','alg','out')]
    dim=v23.upper.resolution(src)
    v23.table(alg,12)
    c=(math/'73-doubles/left.cc').read_text().split('    expect(198,28')[0]
    c+="""
    expect(199,16,64,0);
    expect(200,17,64,0);
    assert(loc[18][200].size()==5);
    for(I b:{1,2,4,8,16})expect(200,18,b,b==2?8:0);
    expect(202,16,2,0);
    cout<<"PASS J on Y16[64], X17[64], X18, W16[2]"<<endl;
}
"""
    subprocess.run([v23.build(c,tmp),alg,src],check=True)
    _,labels,columns=v23.rows(src)
    assert dim[201,19]==5 and dim[202,20]==3
    def eta(n,s):
        col=[0]*dim[n,s]
        for i in range(dim[n+1,s+1]):
            for j,a in columns[n+1,s+1,i].items():
                m,t,k=labels[j]
                if (m,t)==(n,s) and a&1:
                    col[k]^=1<<i
        return col
    assert eta(199,16)[6]==64
    assert eta(200,18)==[0,8,16,0,0]
    assert eta(201,19)==[0,2,2,4,2]
    second={}
    for line in (math/'45-no15/ordinary.txt').read_text().splitlines():
        if line=='-1':
            break
        n,s,i,*a=map(int,line.split())
        second[n,s,i]=a
    assert second[199,16,6]==[0]
    assert all(second[202,17,i]==[0] for i in range(dim[202,17]))
    print("PASS eta on Y16[64], X18, Z19 and second columns on Y16[64], W17")
    c=v23.j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=36')
    subprocess.run([v23.build(c,tmp),alg,src,v23.data/'lin38.res',out,'1'],check=True)
    a=v23.upper.comparison.read(out)
    for s,j in [(19,4),(17,1),(17,5),(17,6)]:
        rows=[r for (n,t,i,k),r in a.items() if (n,t,k)==(200,s,j)]
        assert rows and not any(rows),rows
    print("PASS stabilized Hopf map on X19[16] and X17[98]")

def signed():
    m = runpy.run_path(str(math/'60-incoming32'/'replay.py'))
    m['check'](here/'at21.hpp',(184,209),(14,22),(17,16,14,12,10),'45-no15','',1098)

if __name__=="__main__":
    with TemporaryDirectory() as tmp:
        primary(Path(tmp))
    signed()
