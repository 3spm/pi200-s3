// A partial nu multiple extending over the cofiber of eta through 28.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    int x=cell(192,19,1), a=cell(192,21,1), b=cell(192,21,2);
    int d=cell(191,27,4), y=cell(191,27,1), z=cell(191,27,8);
    List I{x,a,b}, O;
    append(O,191,20,27);
    ac(I);
    direct(I,O);
    for(int p:O){
        for(int q:I)assert(!h(p,q));
        assert(t.entry(b,p)==(p==y?one:zero));
        if(p!=y&&p!=z&&p!=d)assert(t.entry(x,p)==t.entry(a,p));
    }
    t.column(x,195,20,16);
    t.column(z,194,28,0);
    for(int p:P.group[196][28])assert(!h(z,p));
    t.column(d,194,28,0);
    for(int p:P.group[196][28])if(h(d,p))assert(p==cell(196,28,8));
    t.column(cell(197,26,2),196,28,8);
    cout<<"PASS nu from S(192,19)[1] and cofiber through 28"<<endl;

    // First reduction in stem 195.
    int u=cell(196,16,1), v=cell(196,17,1), w=cell(196,18,4);
    List B;
    append(B,195,17,20);
    direct({u},B);
    for(int p:B)if(P.cells[p].s<20)assert(t.entry(u,p)==zero);
    assert(t.entry(u,cell(195,20,8))==one);
    t.column(v,195,19,0);
    t.column(v,195,20,36);
    t.column(w,195,20,32);
    for(int p:P.group[195][20])
        assert(t.entry(p,cell(194,22,4))==(p==cell(195,20,2)?one:zero));
    cout<<"PASS remaining first symbol at 20 modulo 4,8,16,32"<<endl;
}
