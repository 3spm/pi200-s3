// Starred grades are written before shifting.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    const MatrixTest m{c};
    auto unit=[](int n,int s,Id b,int k){
        assert(has_single_bit(b));
        s+=2*k;
        int x=P.index(n,s,countr_zero(b)+k*P.nn[n][s]);
        assert(P.stable[x]==k);
        return x;
    };
    auto Z=[&](int s,Id b){return unit(201,s,b,0);};
    auto T=[&](int s,Id b){return unit(200,s,b,1);};
    List I,U,V;
    for(int s=14;s<=22;s++)for(int x:P.group[201][s]){
        if(P.stable[x]){
            if(x!=unit(201,12,1,1))V.push_back(x);
        }else if(s>=17 && x!=Z(17,2))U.push_back(x);
    }
    I=U; I.insert(I.end(),V.begin(),V.end());
    const int a=T(16,4),b=T(17,2),d=T(17,4),e=T(18,1),f=T(18,16);
    const int q=T(20,4),t=T(21,32),j=cell(200,22,4),k=cell(200,23,2);
    assert(!P.stable[j]&&!P.stable[k]);
    List O{a,b,d,e,f,q,t,j,k};
    direct(I,O);
    for(int x:I)for(int y:I)for(int z:O)if(h(y,z))assert(!h(x,y));
    for(int x:V)for(int y:{e,f,j,k})assert(m.entry(x,y).empty());
    for(int x:U){
        for(int y:{a,b,d})assert(m.entry(x,y).empty());
        assert(m.entry(x,e)==(x==Z(18,1)?one:zero));
        assert(m.entry(x,f)==(x==Z(18,1)||x==Z(18,4)||x==Z(18,8)?one:zero));
        assert(m.entry(x,j)==(x==Z(19,1)?one:zero));
        assert(m.entry(x,k)==(x==Z(20,1)||x==Z(20,4)?one:zero));
        Row r=m.entry(x,q); plus_in(r,m.entry(x,t));
        if(x==Z(18,1)||x==Z(19,1))continue;
        if(x==Z(18,4)||x==Z(18,8))plus_in(r,one);
        if(x==Z(20,1)||x==Z(20,4)){
            plus_in(r,m.entry(Z(20,1),t));
            plus_in(r,m.entry(Z(20,1),q));
        }
        assert(c.equations.reduce(r).empty());
    }
    cout<<"PASS marked R projection, "<<U.size()<<" ordinary and "<<V.size()
        <<" starred inputs, nine tests, zero residual at 21"<<endl;
}
