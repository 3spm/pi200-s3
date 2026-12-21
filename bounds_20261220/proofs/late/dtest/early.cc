#define DIRECT_COVER
#include "bits.cc"
#undef DIRECT_COVER
int main() {
 using namespace bar;
 k=4;low=2;high=3;first=30;lim=206;
 capmem=300;captime=95;
 prepare();
 for(int j:{204,205,206}){
  auto &p=pure(j);
  cout<<j<<" "<<p.h[0].size()<<" "<<p.h[1].size()<<" "<<p.d[0].piv.size()<<" "<<p.d[1].piv.size()<<endl;
 }
}
