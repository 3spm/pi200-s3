#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <unordered_map>
#include <vector>
using namespace std;
using W=uint64_t;
using V=vector<W>;
#include "bitrank.inc"
int main(){
 mt19937_64 rng(45129);
 for(int t=0;t<90;t++){
  Ranks r;
  int m=1+rng()%900,n=1+rng()%260;
  vector<V> dense(m);
  V ids;
  for(int j=0;j<m;j++) ids.push_back(rng());
  int nr=0;
  for(int j=0;j<n;j++){
   V a,b;
   int w=1+rng()%8;
   for(int i=0;i<m;i++) if(rng()%(1<<w)==0){a.push_back(i);b.push_back(ids[i]);}
   int old=nr;
   while(!a.empty()){
    const auto& u=dense[a.back()];
    if(u.empty()){dense[a.back()]=a;nr++;break;}
    V z; set_symmetric_difference(a.begin(),a.end(),u.begin(),u.end(),back_inserter(z));a.swap(z);
   }
   auto add=r.add(b);assert(add==(old!=nr) && r.piv.size()==size_t(nr));
  }
 }
 cout<<"Independent sparse reduction agrees on 90 matrices"<<endl;
}
