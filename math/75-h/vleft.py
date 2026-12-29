"""Mixed secondary equations for the left product at X20 and X21."""
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy
import subprocess
import v23

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent


def primary(src, tmp):
    wide, alg = tmp/'wide', tmp/'alg'
    v23.widen(src,wide)
    v23.table(alg,16)
    c = (here.parent/'73-doubles'/'left.cc').read_text().split('    expect(198,28')[0]
    def edit(a,b):
        nonlocal c
        assert c.count(a)==1
        c = c.replace(a,b)
    edit('top=202, grade=34','top=203, grade=36')
    edit('M==12','M==16')
    edit('for(int d=1;d<M;++d)block(i,d);',
         'for(int d=1;d<M;++d)if(d<12||(G[i].n-d-1>=183 && G[i].s>=11))block(i,d);')
    edit('d++)squares(i,d);','d++)if(d<=12 || (n-d>=183 && s>=12))squares(i,d);')
    c += """
    expect(200,20,1,0);
    expect(200,20,2,0);
    assert(loc[21][202].size()==4 && loc[22][202].size()==3);
    assert(loc[23][203].size()==5);
    for(I b:{1,2,4})expect(202,22,b,0,11);
    assert(loc[20][200].size()>=2);
    for(int j:{0,1})for(int y:loc[21][202]) {
        auto& w=systemJ.W;
        w.bit(G[y].ptr[1]+j);
        if(j==1 && G[y].i==2)w.bit(0);
        while(w.b4[0]){
            I p=w.top();
            assert(p && systemJ.piv.at(p));
            auto row=systemJ.get(systemJ.piv[p]);
            for(I j=1;j<=*row;++j)w.bit(row[j]);
        }
    }
    assert(loc[21][200].size()==6 && loc[22][201].size()==5);
    for(I b:{1,2,4,8,16,32})expect(200,21,b,0,21);
    assert(loc[25][199].size()==4 && loc[26][200].size()==4);
    for(I b:{1,2,4,8})expect(199,25,b,b==4?4:0,11);
    expect(200,21,1,0); expect(200,21,32,0);
    expect(198,21,1,16);
    assert(loc[27][199].size()==5);
    for(I b:{1,2,4,8,16})expect(199,27,b,0,10);
    for(I b:{1,2,4,8})expect(200,22,b,0,59);
    expect(199,22,16,0,27);
    assert(loc[23][201].size()==6 && loc[24][202].size()==7);
    for(I b:{1,2,4,8,16,32})expect(201,23,b,0,111);
    auto zero1=[](int n,int s,I b,I t){
        int x=loc[s][n].at(ctz(b)), y=loc[s+1][n+2].at(ctz(t));
        auto& w=systemJ.W;
        w.bit(G[y].ptr[1]+G[x].i);
        while(w.b4[0]){
            I p=w.top(); assert(p && systemJ.piv.at(p));
            auto row=systemJ.get(systemJ.piv[p]);
            for(I k=1;k<=*row;++k)w.bit(row[k]);
        }
    };
    zero1(199,22,16,4);
    zero1(200,23,16,16);
}
"""
    subprocess.run([v23.build(c,tmp),alg,wide],check=True)
    print("PASS primary J and intervening paths at X20[1], X21 and Y25",flush=True)


def two_rows(src):
    # Primary operations at the two ends in the unshifted resolution.
    _,labels,a = v23.rows(src)
    x = (200,20,0)
    j = labels.index(x)
    outgoing = {y:r[j] for y,r in a.items() if y[0]<=203 and j in r}
    assert outgoing=={(203,21,1):3}
    for i,k in [(2,1),(4,3)]:
        incoming = {labels[t]:m for t,m in a[203,23,i].items() if labels[t][0]>=200}
        assert incoming=={(201,22,k):2, **({(200,22,1):1} if i==4 else {})}

    # The scalar part of the postcomposition in the mixed equations.
    d = {}
    for line in (here.parent/'44-doubling'/'ordinary28.txt').read_text().splitlines():
        if line=='-1':
            break
        n,s,i,*v = map(int,line.split())
        if (n,s)==(204,21):
            d[i]=v
    assert d=={0:[1,0,20],1:[0],2:[1,0,20]}
    assert sum(1 for n,s,_ in labels if (n,s)==(204,21))==len(d)
    print("PASS two degree-three mixed rows and the second columns on stem 204",flush=True)
    def inc(y,low):
        return {labels[t]:m for t,m in a[y].items() if labels[t][0]>=low}
    def out(x,high):
        j = labels.index(x)
        return {y:r[j] for y,r in a.items() if y[0]<=high and j in r}
    assert inc((202,24,4),198)=={(200,23,2):1,(201,23,2):1}
    assert inc((200,23,2),199)=={(199,22,0):1}
    assert inc((201,23,2),199)=={(199,22,0):3}
    assert out((200,20,1),203)=={(202,21,2):1,(203,21,1):2}
    assert out((200,21,0),201)=={}
    assert out((200,21,5),201)=={(201,22,4):1}
    assert out((198,21,0),201)=={(199,22,4):1,(200,22,3):3,(201,22,4):1}
    assert out((199,22,4),201)=={(200,23,4):1}
    assert out((200,22,3),201)=={(200,23,4):1,(201,23,5):1}
    assert out((201,22,4),201)=={}
    d = {}
    for line in (here.parent/'44-doubling'/'ordinary28.txt').read_text().splitlines():
        if line=='-1':
            break
        n,s,i,*v = map(int,line.split())
        d[n,s,i]=v
    for x in [(198,21,0),(200,21,0),(200,21,5)]:
        assert d[x]==[0]
    assert [d[203,22,i] for i in range(5)]==[[1,0,64]]*3+[[0]]*2
    assert sum(1 for n,s,_ in labels if (n,s)==(203,22))==5
    print("PASS three power-of-two mixed rows and their second columns",flush=True)


def signed():
    m = runpy.run_path(str(here.parent/'60-incoming32'/'replay.py'))
    m['check'](here/'vleft.hpp',(183,209),(18,28),(17,16,14,12,10),'44-doubling','28',1234)


if __name__=='__main__':
    with TemporaryDirectory() as td:
        tmp = Path(td)
        src = tmp/'res'
        v23.upper.resolution(src)
        two_rows(src)
        primary(src,tmp)
    signed()
