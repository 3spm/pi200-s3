#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto stable=[](int n,int s){
        List cells;
        for(int x:P.group[n+4][s+3])
            if(P.stable[x]) cells.push_back(x);
        return cells;
    };
    auto unit=[](int y){
        auto u=P.cells[y];
        return Id{1}<<(u.i-P.stable[y]*P.nn[u.n][u.s]);
    };
    auto X=[](int s){
        List cells;
        for(int x:P.group[200][s]) if(!P.stable[x])cells.push_back(x);
        return cells;
    };
    List dims{6,7,9,4,7};
    for(int s=13;s<=17;s++){
        assert(X(s).size()==dims[s-13]);
        for(int x:X(s))for(int y:stable(195,s-1))
            assert(h(x,y)<=1 && t.entry(x,y)==zero);
    }
    cout<<"PASS vanishing of every primary mixed scalar X13 through X17"<<endl;

    // Each third scalar is measured on a unit. When a sum of units
    // is a second cycle only in the aggregate, the diagonal primary
    // matrix and vanishing mixed second columns give no mixed carry.
    auto column=[&](int s,int x,Id mask){
        Row value;
        for(int y:stable(195,s))if(mask&unit(y)){
            assert(h(x,y)<=1);
            plus_in(value,t.entry(x,y));
        }
        return value;
    };
    assert(stable(195,13).size()==7 && stable(195,14).size()==6);
    assert(stable(195,15).size()==9 && stable(195,16).size()==8);
    for(int x:X(13)){
        for(int i:{1,2,4,8,32,80}) assert(column(13,x,i)==zero);
    }
    for(int x:X(14)) if(unit(x)&40){
        for(int i:{1,2,4,8,16,32}) assert(column(14,x,i)==zero);
    }
    for(int x:X(15)) if(unit(x)!=128){
        for(int i=1;i<=256;i*=2)assert(column(15,x,i)==zero);
    }
    for(int x:X(16)) {
        for(int i=1;i<=128;i*=2)assert(column(16,x,i)==zero);
    }
    cout<<"PASS mixed third columns X13, X14[8,32], X15 except 128 and X16"<<endl;

    assert(stable(196,11).size()==2);
    for(int x:stable(196,11))for(int y:stable(195,13)){
        Id mask=unit(x)==1?80:96;
        assert(h(x,y)<=1 && t.entry(x,y)==((mask&unit(y))?one:zero));
    }
    cout<<"PASS second images covering the X13 mixed column"<<endl;
}
