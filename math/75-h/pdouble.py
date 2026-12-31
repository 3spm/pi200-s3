"""Coevaluation of the Hopf comparison and the double on [29,33]."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from c18comp import v23,upper,codebase,j34
from ninth_symmetry import estables as e,prepare

here=Path(__file__).resolve().parent

def primary(t):
    src,alg,out=(t/v for v in ('res','alg','data'))
    upper.resolution(src)
    v23.table(alg,12)
    # The usual sphere-to-sphere comparison, with its prescribed bottom.
    cc=j34.comparison().replace("ceilingN=200; ceilingS=34","ceilingN=203; ceilingS=31")
    subprocess.run([v23.build(cc,t),alg,src,upper.comparison.data/'lin38.res',out,'1'],check=True)
    F=upper.comparison.read(out)
    assert F[200,30,3,3]==1 and F[200,30,3,4]==0 and F[200,30,4,4]==1
    print("PASS F at X30 on 8,16 modulo T29[16] and on 16",flush=True)
    # The additional Moore-source matrix, without a bottom normalization.
    c=codebase().split('    assert(qloc[19]')[0]
    c=c.replace('ceilingN=203; ceilingS=23','ceilingN=203; ceilingS=31').replace('capblocks=100','capblocks=210')
    c+=r"""
    auto zero=[](I k){
        auto &w=B.W; w.bit(k);
        while(w.b4[0]){
          auto p=w.top();assert(p&&B.piv.at(p));
          auto row=B.get(B.piv[p]);
          for(I j=1;j<=*row;++j)w.bit(row[j]);
        }
    };
    assert(qloc[30][200].size()==7 && loc[30][199].size()==5 && loc[30][200].size()==7);
    for(int y:qloc[30][200]){
        auto& x=Q[y];
        for(int z:loc[30][199])if(G[z].i==0||G[z].i==1||G[z].i==4)
            zero(x.top[0]+G[z].i);
        for(int z:loc[30][200])if(x.i!=4 && x.i!=3)
            zero(x.ptr[0]+G[z].i);
    }
    assert(qloc[19][201].size()==4 && loc[19][200].size()==5 && loc[19][201].size()==5);
    for(int y:qloc[19][201])if(Q[y].i<3)
        for(int i=0;i<5;++i){
            zero(Q[y].ptr[0]+i);
            zero(Q[y].top[0]+i);
        }
    cout<<"PASS coevaluation on Y30[1,2,16], the entire Moore top at 30 and both copies at 19"<<endl;
}
"""
    c=c.replace('if(n<3||x.s<1)return;', 'if(n<130||x.s<1)return;')
    a=c.index('    auto& x=Q[0]')
    b=c.index('    for(int i:ordered)for(int d=1;d<=M;++d)feed')
    c=c[:a]+c[b:]
    exe=v23.build(c,t)
    subprocess.run([exe,alg,src,upper.comparison.data/'lin38.res',out,'1'],check=True)

def signed(tmp):
    e.stems=(172,205)
    e.grades=(23,35)
    e.widths=(17,16,14,12,10,8)
    prepare(tmp)
    p=tmp/'pdouble.hpp'
    h=here.parent/'66-hidden19'/'sigma_common.hpp'
    p.write_text((here/p.name).read_text().replace('_SIGMA_',str(h)))
    e.run(p)

if __name__=='__main__':
    with TemporaryDirectory() as td:
        primary(Path(td))
        signed(Path(td))
