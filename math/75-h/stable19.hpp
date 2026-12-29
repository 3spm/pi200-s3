#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    assert(P.group[195][18].size()==4 && P.group[195][19].size()==3);
    auto test=[&](int i,Id b,int j,Id f) {
        int y=cell(194,j,f);
        for(int s=i;s<j;++s)for(int x:P.group[195][s]) {
            bool hit=x==cell(195,i,b);
            assert(h(x,y)==int(hit) && t.entry(x,y)==(hit?one:zero));
        }
    };
    test(18,1,20,8); test(18,2,22,2); test(19,1,21,4);
    int a=cell(196,15,32);
    List out;
    append(out,195,16,18);
    direct({a},out);
    for(int y:out)if(y!=cell(195,18,8))
        assert(t.entry(a,y)==(y==cell(195,18,4)?one:zero));
    t.column(cell(196,16,2),195,18,8);
    cout<<"PASS reduce S(195,18) and exclude S(195,19)[1]"<<endl;
    int u=cell(196,15,4), w=cell(196,16,2);
    int b=cell(195,18,4), v=cell(195,19,2);
    append(out,195,19,19);
    direct({u,a,w},out);
    for(int x:{u,a,w})for(int y:out) {
        if(y==b||y==cell(195,18,8)||y==v||y==cell(195,19,4))continue;
        assert(t.entry(x,y)==zero);
    }
    assert(t.entry(w,v)==zero && t.entry(a,v)==one);
    auto parity=t.entry(u,b);
    plus_in(parity,t.entry(u,v));
    assert(parity==one);
    cout<<"PASS fourth image S(195,19)[2] up to 4"<<endl;
    t.column(cell(195,19,2),196,20,2);
    for(int n:{194,196})for(int s=20;s<=23;++s)for(int y:P.group[n][s])
        assert(!h(cell(195,19,4),y));
    cout<<"PASS eta on residual stable 19 symbols through the tests at 23"<<endl;
}
