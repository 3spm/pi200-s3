#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    int a=cell(196,16,1);
    List O{cell(195,20,8)};
    append(O,195,17,19);
    direct({a},O);
    for(int y:O)assert(t.entry(a,y)==(y==O[0]?one:zero));
    for(int s:{17,18})for(int x:P.group[196][s])
        assert(h(x,O[0])<=1 && t.entry(x,O[0])==zero);
    cout<<"PASS fourth incoming image with bit 8 at S(195,20)"<<endl;
    int u=cell(196,23,4),v=cell(196,25,2);
    List I,Q{u,v};
    append(I,194,21,24);
    append(I,195,20,24);
    append(I,197,20,24);
    append(Q,196,21,22);
    for(int s=22;s<=24;++s)for(int x:P.group[196][s])
        assert(!h(x,u)&&!h(x,v));
    direct(I,Q);
    for(int x:I)for(int y:Q){
        bool b=(x==cell(194,21,8)||x==cell(195,20,8))&&y==cell(196,22,1);
        b |= (x==cell(194,21,4)||x==cell(195,20,2)||x==cell(195,21,4)
              ||x==cell(197,20,1))&&y==cell(196,22,2);
        b |= x==cell(194,24,1)&&y==v;
        b |= x==cell(197,20,8)&&y==cell(196,22,8);
        assert(t.entry(x,y,P.cells[x].n==194)==(b?one:zero));
    }
    for(int x:I)assert(!h(x,cell(194,24,1)));
    cout<<"PASS coextension test on stable Moore classes and eta test on top classes"<<endl;
}
