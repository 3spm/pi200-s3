#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    int p=cell(193,14,2), v=cell(189,16,16), w=cell(189,18,2);
    int k=cell(192,19,4), b=cell(185,17,1);
    int l=cell(188,22,1), r=cell(188,23,1);
    List V{v};append(V,189,17,22);
    direct(V,{l,r});
    for(int x:V){
        Row z=t.entry(x,l);plus_in(z,t.entry(x,r));
        assert(z==(x==w?one:zero));
    }
    cout<<"PASS bottom identity E22[1]+E23[1] = [2]V18"<<endl;
    List I{p,v,b},T{k};
    append(I,193,15,18);append(I,189,17,18);append(I,185,18,18);
    append(T,192,15,18);
    direct(I,T);
    for(int x:I){
        assert(!h(x,w));
        assert(t.entry(x,k)==((x==p||x==v||x==w)?one:zero));
    }
    t.column(b,192,18,15);
    cout<<"PASS pinched obstruction after subtracting sigma at Q18[15]"<<endl;
}
