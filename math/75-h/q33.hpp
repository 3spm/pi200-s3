#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
 using namespace sigma;
 MatrixTest m{c};
 auto q=cell(197,33,64),a=cell(198,33,4),b=cell(198,33,32);
 m.column(a,197,35,8); m.column(b,197,35,8);
 for(int n:{197,198}){
 List I=(n==197?List{q}:List{a,b});
 append(I,n,34,34);append(I,199,33,34);
 List D;append(D,198,34,34); D.push_back(cell(198,35,8));
 direct(I,D);
 for(int x:I)for(int y:D){
 if(h(x,y))for(int z:I)assert(!h(z,x));
 assert(m.entry(x,y)==(x==q && y==D.back()?one:zero));}}
 cout<<"PASS eR and doubling for T33[36] on [33,35]"<<endl;
}
