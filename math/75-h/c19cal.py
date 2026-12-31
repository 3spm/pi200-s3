"""Primary calibration for the two choices at 19."""
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import c20cone as cp

if not __debug__:
    raise RuntimeError("Enable assertions")

tests=r"""
  assert(ua[200][18].size()==5&&sa[201][17].size()==6);
  assert(ua[201][19].size()==5&&ua[202][18].size()==6);
  auto e=[](const cell& x) {
    Id col=0;
    for(auto [y,d,m]:x.out)if(d==2&&(m&1))col^=1u<<U[y].i;
    return col;
  };
  int x=ua[200][18][1];
  assert(e(U[x])==8&&e(U[ua[200][18][2]])==16);
  int seen=0;
  for(auto& f:J[x])if(!f.d){
    assert(f.j==3&&f.row==Row{0});++seen;
  }
  assert(seen==1);
  for(int i:{1,2})for(auto& f:F[199][17][i])assert(f.d);
  for(int i=0;i<ua[202][18].size();i++)
    for(auto& f:F[201][17][i])if(!f.d)assert(f.j>=2);
  for(int i:sa[200][16])for(auto [y,d,m]:S[i].out)
    if(d==2&&(m&1))assert(S[y].i>=2);
  for(int j=0;j<2;j++){
    int y=sa[201][17][j];
    Row q{kval(x,y,0)};
    for(auto& v:F[199][17][1])
      if(v.d==2&&v.t==0&&v.j==j)
        for(auto z:v.row)q.push_back(premul(0,z));
    assert(L.reduce(q).empty());
  }
  for(int y:sa[200][20]){
    Row w{kval(ua[199][21].at(2),y,0),kval(ua[199][21].at(4),y,0)};
    assert(L.reduce(w).empty());
  }
  cout<<"PASS K(20)=0 at U20, J and right eta at 18, first two stable discrepancy coordinates zero"<<endl;
}
"""
def go():
    import c20shift
    rcode=c20shift.code(True)
    cp.lo,cp.hi,cp.a,cp.b,cp.M=188,202,15,23,9
    assert cp.body.count('d<=7')==1
    cp.body=cp.body.replace('d<=7','d<=9')
    cpp=(cp.here/'c20cone.cpp').read_text()
    end=cpp.index('  for(int j=0;j<5;++j)for(auto mask:')
    with TemporaryDirectory()as tmp:
        t=Path(tmp)
        src,exe=t/'cal.cpp',t/'cal'
        src.write_text(cpp[:end]+tests)
        subprocess.run(['c++','-std=c++20','-O2','-I',cp.math/'33-secondary',src,'-o',exe],check=True)
        # R at 23 uses the same primary comparison as the shifted calculation.
        start=rcode.index('    for(int s=17;s<=26;')
        rcode=rcode[:start]+r"""
    assert(qloc[23][200].size()==1&&loc[23][200].size()==5);
    auto& v=Q[qloc[23][200][0]];
    for(int j=0;j<5;j++){
        auto& w=B.W;
        w.bit(v.ptr[0]+j);
        if(j==1)w.bit(0);
        while(w.b4[0]){
            I p=w.top();
            assert(p&&B.piv[p]);
            auto row=B.get(B.piv[p]);
            for(I k=1;k<=*row;k++)w.bit(row[k]);
        }
    }
}
"""
        cp.prepare(t)
        base=t/'res'
        subprocess.run([cp.v23.build(rcode,t),t/'alg',base,base,t/'unused','0'],check=True)

        with (t/'input').open()as f:
            subprocess.run([exe],stdin=f,check=True)
if __name__=='__main__':go()
