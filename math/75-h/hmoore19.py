"""A relative Moore lift of the stable Hopf image from filtration 19."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
import moore
import v23
import j34
from j34 import upper

def codebase():
    c=j34.comparison()
    def edit(a,b):
        nonlocal c
        assert c.count(a)==1,a
        c=c.replace(a,b)
    edit(' I ptr[MAXM+1]{};', ' I ptr[MAXM+1]{},top[MAXM+1]{};')
    edit('void basis(){', 'L lower1[MAXM+1][64]{};\nvoid basis(){')
    edit('  int excess=0;',r"""
  L op=ops[offset[d]+a];
  if(op&255){
    int i=0;while(i<dim[d-1]&&ops[offset[d-1]+i]+1!=op)++i;
    assert(i<dim[d-1]);lower1[d][a]=L(1)<<i;
  }
  int excess=0;""")
    edit(' for(int i:ordered)block(i,0);units=variables-1;',r"""
 auto extra=[](int i,int d){
  auto &x=Q[i];
  if(x.n-1-d<3)return;
  x.top[d]=variables;
  variables+=dim[d]*loc[x.s][x.n-1-d].size();
 };
 for(int i:ordered)extra(i,0);
 for(int i:ordered)block(i,0);
 units=variables-1;""")
    edit(' forbidden.resize(variables);',r"""
 for(int d=1;d<M-1;++d)for(int i:ordered)extra(i,d);
 forbidden.resize(variables);""")
    edit('void logB(int k){',r"""
void extra_feed(int i,int d){
 auto &x=Q[i];
 int n=x.n-d;
 if(n<3||x.s<1)return;
 L test=allowed(d,n+x.s-4);
 for(auto zi:loc[x.s-1][n]){
  auto&z=G[zi];FOREACH(a,test)rowsC[ctz(a)].clear();
  for(auto [pi,y]:x.dx){
   auto&p=Q[pi];int e=p.n-z.n-1;
   if(e>=0){
    I u=p.top[e]+z.i*dim[e];assert(p.top[e]&&e<d);
    FOREACH(v,allowed(e,z.n+z.s-2)){
     L col=matvec(y,offset[d-e],offset[e]+ctz(v),false)&test;
     FOREACH(a,col)rowsC[ctz(a)].push_back(u+ctz(v));
    }
   }
   ++e;
   if(e<0)continue;
   I u=p.ptr[e]+z.i*dim[e];assert(p.ptr[e]&&e<=d);
   L op=0;
   FOREACH(b,y)op^=lower1[d+1-e][ctz(b)];
   FOREACH(v,allowed(e,z.n+z.s-2)){
    L col=matvec(op,offset[d-e],offset[e]+ctz(v),false)&test;
    FOREACH(a,col)rowsC[ctz(a)].push_back(u+ctz(v));
   }
  }
  for(auto [pi,y]:z.inv){
   auto&p=G[pi];int e=x.n-1-p.n;
   if(e<0)continue;
   I u=x.top[e]+p.i*dim[e];assert(x.top[e]&&e<d);
   FOREACH(v,allowed(e,p.n+p.s-2)){
    L col=matvec(y,offset[d-e],offset[e]+ctz(v),true)&test;
    FOREACH(a,col)rowsC[ctz(a)].push_back(u+ctz(v));
   }
  }
  FOREACH(a,test)B.feed(rowsC[ctz(a)],false);
 }
}
void logB(int k){""")
    edit('ceilingN=200; ceilingS=34','ceilingN=203; ceilingS=23')
    edit('L test=allowed(d,n+x.s-1-K);','L test=allowed(d,n+x.s-4);')
    # Only use high layers and no seed normalization.
    c=c.replace('if(n<3||x.s<1)return;', 'if(n<130||x.s<1)return;')
    c=c.replace('z.n+z.s-K','z.n+z.s-2').replace('p.n+p.s-K','p.n+p.s-2')
    a=c.index('    auto& x=Q[0]')
    b=c.index('    for(int i:ordered)for(int d=1;d<=M;++d)feed')
    c=c[:a]+c[b:]
    edit('    dump(argv[4]);',r"""
    for(int i:ordered)for(int d=1;d<M;++d)extra_feed(i,d);
    auto zero=[](I k){
        auto &w=B.W;w.bit(k);
        while(w.b4[0]){
          auto p=w.top();assert(p&&B.piv.at(p));
          auto row=B.get(B.piv[p]);
          for(I j=1;j<=*row;++j)w.bit(row[j]);
        }
    };
    assert(qloc[19][201].size()==4&&loc[19][200].size()==5);
    assert(qloc[19][200].size()==4);
    for(int y:qloc[19][200])zero(Q[y].ptr[0]+4);
    for(int y:qloc[19][201])if(Q[y].i<2)zero(Q[y].top[0]+4);
    cout<<"PASS Moore target comparison on X19 unit 16"<<endl;""")
    return c

def primary(tmp):
    src,alg,out=(tmp/n for n in ('res','alg','out'))
    upper.resolution(src)
    upper.comparison.powers(alg,upper.Algebra(12))
    exe=v23.build(codebase(),tmp)
    subprocess.run([exe,alg,src,upper.comparison.data/'lin38.res',out,'1'],check=True)

def signed(tmp):
    st=moore.st
    st.stems=(181,198)
    st.grades=(12,23)
    widths=(13,12,10,8)
    f=tmp/'data'
    with f.open('w')as g:
        st.tables(g,st.Algebra(22))
        st.primary(g,st.Resolution(st.res/'lin38.res'))
    chk=tmp/'chk.hpp'
    chk.write_text((here/'hmoore19.hpp').read_text().replace('../66-hidden19/',str(Path.cwd()/'math/66-hidden19')+'/'))
    st.run(f,chk,stems=st.stems,grades=st.grades,widths=widths,max_gap=len(widths),extended=True)
if __name__=='__main__':
    with TemporaryDirectory() as td:
        primary(Path(td))
        signed(Path(td))
