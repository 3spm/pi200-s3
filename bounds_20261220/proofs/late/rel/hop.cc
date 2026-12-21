#define PACK_INCLUDED
#include "pack.cc"
#undef PACK_INCLUDED
int main(int argc,char**argv){
 using namespace bar;
 map<pair<int,int>,int> lo,hi;
 FILE*fp=fopen(argv[1],"rb");assert(fp);int z[4];
 while(fread(z,4,4,fp)==4){
  auto key=make_pair(z[0],z[1]);
  if(!lo.count(key))lo[key]=z[2];
  hi[key]=z[2]+1;assert(fseek(fp,8*z[3],SEEK_CUR)==0);
 }
 fclose(fp);
 map<pair<int,int>,vector<V>> g;
 for(int j=2;j<argc;j++){
  FILE*f=fopen(argv[j],"rb");assert(f);
  while(fread(z,4,4,f)==4){
   auto key=make_pair(z[0],z[1]);
   V v(z[3]);assert(fread(v.data(),8,v.size(),f)==v.size());
   assert(g[key].size()==z[2]);g[key].push_back(std::move(v));
  }
  fclose(f);
 }
 for(const auto&[key,vs]:g){
  auto[s,t]=key;
  for(int a=8;a<=128;a*=2){
   auto src=make_pair(s-1,t-a);
   int base=lo[src],n=hi[src]-base;assert(n<63);
   cout<<s<<" "<<t<<" "<<a<<" "<<n<<" "<<vs.size();
   for(const auto&v:vs){
    W row=0;
    for(W u:v)if((u&mask)==a){
     int j=id(u)-base;assert(j>=0&&j<n);row^=W(1)<<j;
    }
    cout<<" "<<row;
   }
   cout<<endl;
  }
 }
}
