#include "_SIGMA_"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto T=[](int s,int b){return cell(195,s,b);};
    auto U=[](int s,int b){return cell(196,s,b);};
    t.column(T(29,8),194,31,2);
    t.column(T(29,16),194,31,0);
    List I{T(29,16)};
    append(I,195,30,32);
    append(I,196,29,32);
    List O{T(33,2),T(33,4)};
    direct(I,O);
    for(int u:I) for(int v:O){
        bool on=u==U(29,1) || (u==T(30,8)&&v==T(33,4));
        assert(t.entry(u,v)==(on?one:zero));
    }
    assert(!h(T(29,16),T(30,8)));
    for(int u:P.group[196][28])assert(!h(u,T(30,8)));
    cout<<"PASS double via T30[8] and no change from U28"<<endl;
}
