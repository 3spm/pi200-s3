"""The preimage of the primary right Hopf comparison on the Moore source."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys
if not __debug__:
    raise RuntimeError('Keep assertions enabled')
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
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
 L test=allowed(d,n+x.s-3);
 for(auto zi:loc[x.s-1][n]){
  auto&z=G[zi];FOREACH(a,test)rowsC[ctz(a)].clear();
  for(auto [pi,y]:x.dx){
   auto&p=Q[pi];int e=p.n-z.n-1;
   if(e<0)continue;
   I u=p.top[e]+z.i*dim[e];assert(p.top[e]&&e<d);
   FOREACH(v,allowed(e,z.n+z.s-1)){
    L col=matvec(y,offset[d-e],offset[e]+ctz(v),false)&test;
    FOREACH(a,col)rowsC[ctz(a)].push_back(u+ctz(v));
   }
  }
  for(auto [pi,y]:z.inv){
   auto&p=G[pi];int e=x.n-1-p.n;
   if(e>=0){
    I u=x.top[e]+p.i*dim[e];assert(x.top[e]&&e<d);
    FOREACH(v,allowed(e,p.n+p.s-1)){
     L col=matvec(y,offset[d-e],offset[e]+ctz(v),true)&test;
     FOREACH(a,col)rowsC[ctz(a)].push_back(u+ctz(v));
    }
   }
   ++e;
   if(e<0)continue;
   I u=x.ptr[e]+p.i*dim[e];assert(x.ptr[e]&&e<=d);
   L op=0;
   FOREACH(b,y)op^=lower1[d+1-e][ctz(b)];
   FOREACH(v,allowed(e,p.n+p.s-1)){
    L col=matvec(op,offset[d-e],offset[e]+ctz(v),true)&test;
    FOREACH(a,col)rowsC[ctz(a)].push_back(u+ctz(v));
   }
  }
  FOREACH(a,test)B.feed(rowsC[ctz(a)],false);
 }
}
void logB(int k){""")
    edit('ceilingN=200; ceilingS=34','ceilingN=203; ceilingS=23')
    edit('    dump(argv[4]);',r"""
    for(int i:ordered)for(int d=1;d<M;++d)extra_feed(i,d);
    assert(qloc[19][201].size()==4&&loc[19][200].size()==5);
    for(int y:qloc[19][201]){
      auto &x=Q[y];
      if(x.i==3) continue;
      for(int z:loc[19][200]){
        auto &w=B.W;
        w.bit(x.top[0]+G[z].i);
        while(w.b4[0]){
          auto p=w.top();assert(p&&B.piv.at(p));
          auto row=B.get(B.piv[p]);
          for(I k=1;k<=*row;++k)w.bit(row[k]);
        }
      }
    }
    cout<<"PASS the extra scalar from X19 to S(196,18) misses 1, 2, 4"<<endl;""")
    c=c.replace('L test=allowed(d,n+x.s-3);','L test=allowed(d,n+x.s-4);')
    c=c.replace('L test=allowed(d,n+x.s-1-K);','L test=allowed(d,n+x.s-2-K);')
    return c

def main():
    with TemporaryDirectory() as td:
        t=Path(td)
        src,alg,out=(t/name for name in ('res','alg','out'))
        d=upper.resolution(src)
        upper.comparison.powers(alg,upper.Algebra(12))
        _,labels,columns=v23.rows(src)
        cells=tuple(labels.index((200,19,i)) for i in range(5))
        assert d[200,19]==5 and d[200,20]==4
        assert not any(columns[200,20,j].get(i,0) for j in range(4) for i in cells)
        exe=v23.build(codebase(),t)
        subprocess.run([exe,alg,src,upper.comparison.data/'lin38.res',out,'1'],check=True)

if __name__=='__main__':
    main()
