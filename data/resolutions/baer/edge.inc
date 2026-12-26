// Project comparison from the next unstable stem, known only through the
// degree-truncated relations, onto a certified subspace in the stable Moore term.
#include "trail.inc"
int endpoint,chainDepth=1;
vector<int> loose[120][MAXM+1];
void reserveEdge(){
 endpoint=variables;
 assert(ceilingS<120);
 int width=0;
 for(int f=2;f<=ceilingS;f++)width=max(width,int(qloc[f][ceilingN+1].size()));
 assert(width<64&&ceilingN>=M+4);
 for(int f=1;f<=ceilingS;f++){
  for(int d=1;d<M&&ceilingN+1-d>=4;d++){
   for(int j=0;j<width;j++){
    loose[f][d].push_back(variables);
    variables+=dim[d]*loc[f][ceilingN+1-d].size();
   }
  }
 }
}
L descend(int f,L mask){
 L z=0;
 FOREACH(g,mask)for(auto [p,y]:Q[qloc[f][ceilingN+1][ctz(g)]].dx)
    if(Q[p].n==ceilingN+1){assert(y==1);z^=L(1)<<Q[p].i;}
 return z;
}
inline void genrows(int f,int slot,L mask,int zi,bool previous){
 auto&xs=qloc[f][ceilingN+1];auto&z=G[zi];int d=ceilingN+2-z.n;
 assert(d>=2&&d<=M&&z.s==f-1);
 for(int a=0;a<dim[d];a++)rowsC[a].clear();
 FOREACH(g,mask){
  auto&q=Q[xs[ctz(g)]];
  for(auto [pi,y]:q.dx){
   auto&p=Q[pi];int e=p.n-z.n;
   if(e<0||p.n==ceilingN+1)continue;
   I u=p.ptr[e]+z.i*dim[e];assert(p.ptr[e]&&e<d&&u<endpoint);
   FOREACH(v,allowed(e,z.n+z.s-2)){
    I k=u+ctz(v);if(forbidden[k])continue;
    L col=matvec(y,offset[d-e],offset[e]+ctz(v),false);
    FOREACH(a,col)rowsC[ctz(a)].push_back(k);
   }
  }
 }
 // Independent coordinates for the map on the weighted sum of the current
 // generators, except its unit is required to vanish.
 for(auto [pi,y]:z.inv){
  auto&p=G[pi];int e=ceilingN+1-p.n;if(e<=0)continue;
  I u=loose[f][e][slot]+p.i*dim[e];assert(loose[f][e][slot]&&e<d&&u>=endpoint);
  FOREACH(v,allowed(e,p.n+p.s-2)){
   L col=matvec(y,offset[d-e],offset[e]+ctz(v),true);
   FOREACH(a,col)rowsC[ctz(a)].push_back(u+ctz(v));
  }
 }
 // The same-stem Moore entries in the preceding stage can reach this z
 // only with a left Sq^1. The previous test uses these very coordinates.
 if(!previous){assert(descend(f,mask)==0);return;}
 int e=d-1;I u=loose[f-1][e][slot]+z.i*dim[e];
 FOREACH(v,allowed(e,z.n+z.s-2)){
  L col=matvec(1,offset[1],offset[e]+ctz(v),false);
  FOREACH(a,col)rowsC[ctz(a)].push_back(u+ctz(v));
 }
}
void single(RecordingTrail&T,int f,L mask,int slot,bool previous){
 for(int d=2;d<=M;d++){
  int n=ceilingN+2-d;if(n<4)break;
  L bitset=allowed(d,n+f-3);
  for(int zi:loc[f-1][n]){
   genrows(f,slot,mask,zi,previous);
   FOREACH(a,bitset)T.feed(rowsC[ctz(a)],false,slot,zi,ctz(a));
  }
 }
}
bool hasPrevious(int f){
 bool r=false;
 for(int k=0;k<qloc[f][ceilingN+1].size();k++){
  L a=descend(f,L(1)<<k);
  if(a){assert(f>=3&&!descend(f-1,a));r=true;}
 }
 return r;
}
void hypothesis(RecordingTrail&T,int f,L mask,int slot){
 bool previous=hasPrevious(f);
 if(previous)single(T,f-1,descend(f,mask),slot,false);
 single(T,f,mask,slot,previous);
}
V contract(Matrix&A,const vector<Eq>&g,int xi){
 int f=Q[xi].s;auto&W=A.W;
 for(Eq e:g){
  int r=G[e.zi].s+1;L mask=L(1)<<Q[xi].i;
  for(int j=f;j>r;j--)mask=descend(j,mask);
  assert(r==f||r==f-1);
  genrows(r,0,mask,e.zi,r==f&&hasPrevious(f));
  for(auto v:rowsC[e.k])W.bit(v);
 }
 V out;
 while(W.b4[0]){
  auto k=W.top();assert(k<endpoint);
  if(!A.piv[k]){out.push_back(k);W.bit(k);continue;}
  auto p=A.get(A.piv[k]);I n=*p++;
  while(n--)W.bit(*p++);
 }
 return out;
}
#include "test.inc"
