"""Rebuild the S5 suspension and unstable composition checks."""
from pathlib import Path
import tempfile,sys,subprocess,os
if not __debug__:raise RuntimeError('Enable assertions')
project=Path(sys.argv[1] if len(sys.argv)>1 else os.environ['OLD']).resolve()
def run(cmd,cwd,**kwargs):
    return subprocess.run(list(map(str,cmd)),cwd=cwd,check=True,text=True,stderr=subprocess.PIPE,**kwargs)
with tempfile.TemporaryDirectory() as tmp:
    P=Path(tmp)
    src=(project/'work/src/compact.cpp').read_text()
    target='assert(argc==5);n=3;'
    assert src.count(target)==1
    (P/'sphere.cpp').write_text(src.replace(target,'assert(argc==5);n=atoi(getenv("BOTTOM"));'))
    for stem,path in [('sphere',P/'sphere.cpp'),('suspend',project/'lower_20261215/bockstein/suspend.cpp')]:
        run([os.environ.get('CXX','c++'),'-std=c++20','-O2',path,'-o',P/stem],P)
    dim={}
    for n in [5,31]:
        folder=P/f'b{n}';folder.mkdir()
        with (folder/'dims').open('w')as out:
            run([P/'sphere',n+65 if n<10 else n+37,11 if n<10 else 6,1,0],folder,stdout=out,env={**os.environ,'BOTTOM':str(n)})
        for line in (folder/'dims').read_text().splitlines():
            s,t,c,*_=map(int,line.split())
            if c>=0:dim[n,t-s,s]=c
    def op(n,r,f,t):
        folder=P/f'c{n}'
        inputs=[int(l.split()[2])for l in (folder/f'sq{f}.txt').read_text().splitlines() if int(l.split()[1])==n+r+f]
        outputs=[l.split()[3:]for l in (folder/f'sq{f+1}.txt').read_text().splitlines()if int(l.split()[1])==n+r+f+t]
        return [sum((f'{i}/{t}'in l)<<j for j,l in enumerate(outputs))for i in inputs]
    def compare(n,m,depth,inputs):
        folder=P/f'c{n}';folder.mkdir()
        with (folder/'dims').open('w')as out:
            run([P/'suspend',m,depth,1,0],folder,stdout=out,input=inputs,env={**os.environ,'BOTTOM':str(n)})
        for line in (folder/'dims').read_text().splitlines():
            s,t,c,*_=map(int,line.split())
            if c>=0:dim[n,t-s,s]=c
        def columns(name,absolute,s):
            rows=[tuple(map(int,l.split())) for l in (folder/name).read_text().splitlines()]
            return [sum(1<<k for x,f,i,k in rows if (x,f,i)==(absolute,s,j))for j in range(dim[n,absolute,s])]
        return columns
    E=compare(3,67,11,'e5 5 2 0 0 ../b5\n')
    assert all(not dim[3,m,s] for m in [27,28,29] for s in range(1,5))
    assert dim[3,27,5]==dim[3,30,6]==dim[3,65,11]==1
    assert dim[3,63,10]==0
    assert dim[3,64,10]==2
    assert all(not dim[3,66,s]for s in range(1,8))
    assert E('e5',65,11)==[2]
    assert E('e5',28,5)==[2]
    assert E('e5',30,6)==[0]
    assert op(3,61,10,2)==[1,0]
    print('E² U(65,11) and U(28,5) -> [2], E² U(30,6) -> [0], η on U(64,10) -> [1,0]')
    k=compare(29,67,6,'k5 5 1 5 1 ../b5\n')
    assert [dim[29,65,s]for s in range(1,5)]==[0,0,0,1]
    assert op(29,36,4,2)==[0]
    assert k('k5',29,1)==[2]
    assert k('k5',66,6)==[0,0]
    assert k('k5',67,6)==[4,0,0]
    print('η on U29(65,4) -> [0], E²k after suspension of U29(66,6) -> [0,0]')
    v=compare(33,67,2,'nu31 31 1 1 0 ../b31\n')
    assert [dim[33,65,s]for s in [1,2]]==[0,2]
    assert v('nu31',33,1)==[1]
    assert v('nu31',65,2)==[0,0]
    assert v('nu31',67,2)==[1,1]
    assert dim[31,66,4]==0
    print('ν31 after suspension of U33(65,2) -> [0,0], U31(66,4) = 0')
