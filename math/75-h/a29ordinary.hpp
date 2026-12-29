#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto stable=[](int n,int s){
        List cells;
        for(int x:P.group[n+3][s+3])if(P.stable[x])cells.push_back(x);
        return cells;
    };
    auto ord=[](int n,int s){
        List cells;
        for(int x:P.group[n][s])if(!P.stable[x])cells.push_back(x);
        return cells;
    };
    auto unit=[](int y){
        auto u=P.cells[y];
        return Id{1}<<(u.i-P.stable[y]*P.nn[u.n][u.s]);
    };
    assert(ord(185,12).size()==5 && ord(185,13).size()==2);
    assert(stable(181,12).size()==4 && stable(182,15).size()==9);
    for(int x:ord(185,12))if(unit(x)&14){
        for(int y:stable(181,11))assert(h(x,y)<=1 && t.entry(x,y)==zero);
        for(int y:stable(181,12))if(unit(y)&10)
            assert(h(x,y)<=1 && t.entry(x,y)==zero);
    }
    for(int x:ord(185,13))for(int y:stable(181,12))
        assert(h(x,y)<=1 && t.entry(x,y)==zero);
    assert(ord(186,15).size()==5 && ord(186,16).size()==5);
    for(int x:ord(186,15))if(unit(x)!=8){
        for(int y:stable(182,14))assert(h(x,y)<=1 && t.entry(x,y)==zero);
        int z=stable(182,15).front();
        assert(unit(z)==1 && h(x,z)<=1 && t.entry(x,z)==zero);
    }
    for(int x:ord(186,16)){
        int z=stable(182,15).front();
        assert(h(x,z)<=1 && t.entry(x,z)==zero);
    }
    cout<<"PASS mixed Moore third tests for ordinary 185.12 and 186.15"<<endl;
}
