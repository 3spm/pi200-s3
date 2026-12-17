// Chain comparison lifting multiplication on the left by a fixed class.
#include "matrix.inc"
struct CV{
 int n,s,i; // n is the input unstable stem, s its Adams filtration
 vector<pair<int,L>> dx;
 I ptr[MAXM+1]{};
};
vector<CV> Q;
vector<int> qloc[123][270];
int ceilingN,ceilingS,stem,filtration,component;
L masks[MAXM+1][MAXM+1];
L allowed(int d,int u){assert(u>=0);return masks[d][min(u,M)];}
void basis(){
 vector<L> ops={0};
 for(int d=1;d<=M;d++){
  vector<L> z;
  for(int i=0;(2<<i)-1<=d;++i){
   int e=d-((2<<i)-1);
   for(int j=offset[e];j<offset[e+1];j++)z.push_back(ops[j]+(L(1)<<(8*i)));
  }
  sort(z.begin(),z.end());z.erase(unique(z.begin(),z.end()),z.end());
  assert(z.size()==dim[d]);
  ops.insert(ops.end(),z.begin(),z.end());
 }
 for(int d=0;d<=M;d++)for(int a=0;a<dim[d];a++){
  int excess=0;
  for(auto x=ops[offset[d]+a];x;x>>=8)excess+=x&255;
  for(int j=excess;j<=M;j++)masks[d][j]|=L(1)<<a;
 }
}
void input(const string&fn){
 ifstream file(fn);int a,b,c,d,r;
 file>>a>>b>>c>>d>>r;vector<int> order(r,-1);
 assert(file&&a==0&&c==3&&d-stem>=ceilingN&&b-filtration>=ceilingS);
 for(int i=0;i<r;i++){
  int n,s,k,m;file>>n>>s>>k>>m;n-=stem;s-=filtration;
  bool skip=n<3||s<0||n>ceilingN+1||s>ceilingS;
  if(!skip){
   auto& J=qloc[s][n];
   assert(J.size()==k);J.push_back(Q.size());order[i]=Q.size();
   Q.push_back({n,s,k});
  }
  while(m--){
   int j;L w;file>>j>>w;
   if(skip||order[j]<0)continue;
   assert(file&&j<i&&order[j]>=0);
   int r=order[j];int e=n+1-Q[r].n;
   assert(Q[r].s==s-1&&e>=1);
   if(e<=M)Q.back().dx.emplace_back(r,w);
  }
 }
}
Matrix B;
vector<unsigned char> forbidden;
vector<pair<int,int>> name(1);
vector<int> ordered;
int units,variables=1,mode;
void gauge(int s,int n){
 if(s+1>high)return;
 int start[MAXM+1]{},width=0;
 for(int d=1;d<=M-1&&n-d>=3;d++){
  start[d]=width;width+=dim[d]*loc[s][n-d].size();
 }
 if(!width)return;
 vector<V> tab(width);
 Work W;W.init(width);
 int k=0;
 for(int e=0;e<M-1&&n-1-e>=3;e++){
  for(int pi:loc[s+1][n-1-e]){
   auto&p=G[pi];
   FOREACH(b,allowed(e,p.n+p.s-1)){
    for(auto [zi,y]:p.dx){
     auto&z=G[zi];int d=n-z.n;if(d>=M)continue;
     L col=matvec(y,offset[d-e],offset[e]+ctz(b),true)&allowed(d,z.s+z.n-1);
     int u=start[d]+z.i*dim[d];
     FOREACH(a,col)W.bit(width-1-u-ctz(a));
    }
    while(W.b4[0]){
     int i=W.top();
     if(tab[i].empty()){W.clear([&](I j){tab[i].push_back(j);});k++;break;}
     for(int j:tab[i])W.bit(j);
    }
   }
  }
 }
 if(!k)return;
 for(int d=1;d<=M-1&&n-d>=3;d++)
  for(int a=0;a<dim[d]*loc[s][n-d].size();a++){
   if(!tab[width-1-start[d]-a].empty())for(int i:qloc[s][n])forbidden[Q[i].ptr[d]+a]=1;
  }
}
void reserveEdge();
void labels(){
 for(int i=0;i<Q.size();i++)if(Q[i].n<=ceilingN)ordered.push_back(i);
 if(mode&4)sort(ordered.begin(),ordered.end(),[](int i,int j){return tie(Q[i].n,Q[i].s,Q[i].i)<tie(Q[j].n,Q[j].s,Q[j].i);});
 auto block=[&](int i,int d){
  auto&x=Q[i];
  if(x.n-d<3)return;
  x.ptr[d]=variables;
  for(auto z:loc[x.s][x.n-d]){
   if(!d)name.emplace_back(i,z);
   variables+=dim[d];
  }
 };
 for(int i:ordered)block(i,0);units=variables-1;
 if(mode&2)for(int d=1;d<M;d++)for(int i:ordered)block(i,d);
 else for(int i:ordered)for(int d=1;d<M;d++)block(i,d);
 reserveEdge();
 forbidden.resize(variables);
 if(mode&1)for(int s=0;s<=ceilingS;s++)for(int n=3;n<=ceilingN;n++)if(!qloc[s][n].empty())gauge(s,n);
 B.init(variables,units);
 assert(qloc[2][6].size()==1 &&loc[2][6].size()==1);
 B.feed(V{Q[qloc[2][6][0]].ptr[0]},true);
 cerr<<"labels "<<variables-1<<" units "<<units<<" fixed "<<count(forbidden.begin(),forbidden.end(),1)<<" time "<<elapsed()<<" peak "<<rss()<<endl;
}
vector<V> rowsC(64);
void feed(int i,int d){
 auto &x=Q[i];
 int n=x.n+1-d;
 if(n<3||x.s<1)return;
 L test=allowed(d,n-3);
 for(auto zi:loc[x.s-1][n]){
  auto&z=G[zi];FOREACH(a,test)rowsC[ctz(a)].clear();
  for(auto [pi,y]:x.dx){
   auto&p=Q[pi];int e=p.n-z.n;
   if(e<0)continue;
   I u=p.ptr[e]+z.i*dim[e];assert(p.ptr[e]&&e<d);
   FOREACH(v,allowed(e,z.n+z.s-1)){
    I k=u+ctz(v);if(forbidden[k])continue;
    L col=matvec(y,offset[d-e],offset[e]+ctz(v),false)&test;
    FOREACH(a,col)rowsC[ctz(a)].push_back(k);
   }
  }
  for(auto [pi,y]:z.inv){
   auto&p=G[pi];int e=x.n-p.n;if(e<0)continue;
   I u=x.ptr[e]+p.i*dim[e];assert(x.ptr[e]&&e<d);
   FOREACH(v,allowed(e,p.n+p.s-1)){
    I k=u+ctz(v);if(forbidden[k])continue;
    L col=matvec(y,offset[d-e],offset[e]+ctz(v),true)&test;
    FOREACH(a,col)rowsC[ctz(a)].push_back(k);
   }
  }
  FOREACH(a,test)B.feed(rowsC[ctz(a)],false);
 }
}
void logB(int k){
 cerr<<"band "<<k<<" rank "<<B.rank<<" entries "<<B.nz<<" units "<<B.target<<" affine "<<B.nonzero<<" adds "<<B.reductions<<" time "<<elapsed()<<" peak "<<rss()<<endl;
}
void dump(string p){
 ofstream out(p);assert(out);
 for(int j=1;j<=units;j++){
  auto [i,k]=name[j];auto&x=Q[i];auto&z=G[k];
  out<<j<<" "<<x.n<<" "<<x.s<<" "<<x.i<<" "<<z.i;
  if(B.piv[j]){
   auto q=B.get(B.piv[j]);int r=*q++;assert(q[r-1]==j);
   for(int a=0;a<r;a++)out<<" "<<q[a];
  }
  out<<"\n";
 }
}
void project(string file){
 ofstream out(file+".proj");assert(out);
 int width=6,low=182;
 for(int i:ordered){
   auto &x=Q[i];
   if(x.s<11||x.s>28||x.n<low)continue;
   for(int d=0;d<=width&&d<M;d++){
     for(int zi:loc[x.s][x.n-d]){
       auto &z=G[zi];assert(x.ptr[d]);
       for(int a=0;a<dim[d];a++){
         int j=x.ptr[d]+z.i*dim[d]+a;
         V result;
         if(!forbidden[j]){
           B.W.bit(j);
           while(B.W.b4[0]){
             I k=B.W.top();
             if(!B.piv[k]){result.push_back(k);B.W.bit(k);continue;}
             auto r=B.get(B.piv[k]);int p=*r++;
             for(int a=0;a<p;a++)B.W.bit(r[a]);
           }
         }
         if(result.empty())continue;
         out<<d<<" "<<z.n<<" "<<z.s<<" "<<z.i<<" "<<x.i<<" "<<a;
         for(int r:result)out<<" "<<r;
         out<<"\n";
       }
     }
   }
 }
}
void reserveEdge(){}
void test(Matrix&){}
int main(int argc,char**argv){
 assert(argc==14);stem=atoi(argv[11]);filtration=atoi(argv[12]);component=atoi(argv[13]);
 algebra(argv[1]);load(argv[2]);
 ceilingN=atoi(argv[4]);ceilingS=atoi(argv[5]);
 int w=atoi(argv[6]);mode=atoi(argv[7]);eager=atoi(argv[8]);capblocks=atoi(argv[9]);
 assert(ceilingN<=rightN&&ceilingS<=high&&2<=w&&w<=M);
 M=w;basis();input(argv[3]);labels();
 try{
  if((mode&8)){
   for(int j=1;j<=M;j++){
    for(int i:ordered)feed(i,j);
    logB(j);if(!(j%4))dump(argv[10]);
   }
  }else{
   int last=-1;
   for(int i:ordered){
    int z=mode&4?Q[i].n:Q[i].s;
    if(z!=last){if(last>=0&&(!(mode&4)||!(last%10))){logB(last);dump(argv[10]);}last=z;}
    for(int j=1;j<=M;j++)feed(i,j);
   }
   logB(last);
  }
  dump(argv[10]);
  project(argv[10]); test(B);
 }catch(memory_limit&){cerr<<"memory limit"<<endl;return 3;}
 catch(inconsistency&){cerr<<"INCONSISTENT "<<B.rank<<endl;return 4;}
}
