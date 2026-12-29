#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    int x=cell(195,18,1), b=cell(194,20,8), z=cell(194,24,1);
    t.column(x,195,19,4);
    t.column(x,194,20,8);
    assert(!h(x,z));
    cout<<"PASS primary double of S(195,18)[1], second obstruction and absence of S(194,24)[1]"<<endl;
    int u=cell(196,23,4), v=cell(196,25,2);
    List I{b},Q{u,v};
    append(I,194,21,24);
    append(I,195,20,24);
    append(I,197,20,24);
    append(Q,196,21,22);
    for(int s=22;s<=24;++s)for(int a:P.group[196][s])assert(!h(a,u)&&!h(a,v));
    direct(I,Q);
    for(int a:I) for(int y:Q){
        bool f=(a==b||a==cell(194,21,8)||a==cell(195,20,8))&&y==cell(196,22,1);
        f |= (a==cell(194,21,4)||a==cell(195,20,2)||a==cell(195,21,4)
              ||a==cell(197,20,1))&&y==cell(196,22,2);
        f |= a==cell(197,20,8)&&y==cell(196,22,8);
        f |= a==z&&y==v;
        assert(t.entry(a,y,P.cells[a].n==194)==(f?one:zero));
    }
    for(int a:I)assert(!h(a,z));
    cout<<"PASS Moore cone with additional bottom S(194,20)[8]"<<endl;
}
