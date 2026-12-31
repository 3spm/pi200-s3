// On the two-cell source and its eta cone, through filtration 17.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto T=[](int s,Id i){return cell(195,s,i);};
    auto U=[](int s,Id i){return cell(196,s,i);};
    auto V=[](int s,Id i){return cell(197,s,i);};
    auto W=[](int s,Id i){return cell(198,s,i);};
    auto block=[](int n,int a,int b){List l;append(l,n,a,b);return l;};
    for(auto m:{1,4})t.column(U(17,m),196,18,0);
    List o=block(196,17,18);
    append(o,195,17,19);
    append(o,197,17,17);
    direct({U(16,1)},o);
    for(int y:o)assert(t.entry(U(16,1),y)==zero);
    int a=U(15,16),b=U(16,2);
    List S{a,b,W(15,8),W(15,32),W(15,128)};
    List D=block(197,16,17);
    append(D,198,16,16);
    int split=W(15,2);
    S.push_back(split);
    ac(S);direct(S,D);
    for(int y:D){
        Row v;
        for(int x:S)if(x!=split)plus_in(v,t.entry(x,y));
        assert(t.entry(split,y)==(y==V(17,8)?one:zero));
        if(y!=V(17,8))assert(v.empty());
    }
    assert(t.entry(a,W(16,8))==one);
    t.column(V(15,8),198,16,0);
    t.column(V(15,64),198,16,0);
    cout<<"PASS lifts of the connecting changes over the Moore parameter and its eta cone"<<endl;
}
