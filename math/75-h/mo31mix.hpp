#define FZ_LONG
#include "fz20.hpp"
void check(const Computation& c){
    using namespace fz;
    MatrixTest t{c};
    auto W=[](int s,Id i){return cell(202,s,i);};
    List a{X(19,16)};
    insert(a,block(201,19,19,false));
    List d=block(201,20,20,false);
    insert(d,block(202,20,20,false));
    for(int y:d)if(y!=Z(20,32)&&y!=W(20,2)&&y!=W(20,4))
        for(int x:a)if(P.degree(x,y)>=2)assert(!h(x,y));
    assert(t.entry(X(19,16),Z(20,32))==one);
    for(int y:block(200,21,21,true))if(y!=U(18,4)&&y!=U(18,8))
        for(int x:a)assert(!h(x,y));
    for(int y:block(199,21,21,true))assert(!h(X(19,16),y));
    cout<<"PASS primary supports of F on m and of the shifted right product on m"<<endl;
    List s{Z(20,32),W(20,2),W(20,4)};
    insert(s,block(201,21,23,false));insert(s,block(202,21,23,false));
    List out=block(201,22,23,true);
    insert(out,block(200,22,23,true));
    out.push_back(V(21,1));
    for(int x:s)for(int y:out)assert(!h(x,y));
    // No changes along the first layer in the stable part can reach the two earlier tests.
    for(int n:{201,202})for(int x:block(n,21,23,true))assert(!h(x,V(21,1)));
    assert(out.size()>1);
    cout<<"PASS F on the Moore right product vanishes through 20 and misses V21[1]"<<endl;
}
