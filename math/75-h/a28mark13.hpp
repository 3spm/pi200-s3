// Marked comparison on the Moore coextension of eta.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto u=[](int n,int s,Id b,int k=0){
        int j=s+2*k;
        int x=P.index(n,j,countr_zero(b)+k*P.nn[n][j]);
        assert(has_single_bit(b)&&P.stable[x]==k);
        return x;
    };
    auto D=[&](int s,Id b,int k=0){return u(196,s,b,k);};
    auto Q=[&](int s,Id b,int k=0){return u(197,s,b,k);};
    auto T=[&](int s,Id b,int k=0){return u(198,s,b,k);};
    auto Y=[&](int s,Id b,int k=0){return u(199,s,b,k);};
    auto X=[&](int s,Id b,int k=0){return u(200,s,b,k);};
    auto entry=[&](int x,int y){return m.entry(x,y,P.degree(x,y)==3?1:0);};
    List I{T(16,128),Q(17,32),Q(14,16,1)};
    for(int j=16;j<=19;++j){
        for(int x:P.group[197][j])if(j>=18||(j==17&&P.stable[x]))I.push_back(x);
        for(int x:P.group[198][j])if(j>=17||(P.stable[x]&&x!=T(14,4,1)))I.push_back(x);
    }
    auto erase_units=[&](List v){
        for(int x:v){assert(count(I.begin(),I.end(),x)==1);erase(I,x);}
    };
    auto check_row=[&](int y,List support){
        direct(I,{y});
        for(int x:I)assert(entry(x,y)==(count(support.begin(),support.end(),x)?one:zero));
    };
    int a=T(16,128),b=Q(17,32),d=Q(14,16,1);
    int e=Q(15,16,1),f=Q(15,8,1),g=T(17,32),j=T(14,16,1);
    check_row(D(17,4,1),{d,e});
    check_row(D(17,32,1),{d,e,Q(15,1,1)});
    erase_units({Q(15,1,1)});
    check_row(D(18,1,1),{Q(18,1)});
    check_row(D(20,2),{Q(18,2)});
    erase_units({Q(18,1),Q(18,2)});
    check_row(D(18,32,1),{b,f});
    check_row(Q(17,1,1),{T(17,1)});
    check_row(Q(17,2,1),{T(17,2)});
    erase_units({T(17,1),T(17,2)});
    check_row(Q(19,4),{a,g});
    // In the quotient, the normalized composite lifts through 18.
    List V=I;
    for(int s=16;s<18;++s)for(int x:P.group[200][s])if(!P.stable[x])V.push_back(x);
    direct(V,{Y(18,64)});
    for(int x:V)assert(entry(x,Y(18,64))==(x==T(17,16)?one:zero));
    erase_units({T(17,16)});
    check_row(Q(17,128,1),{T(14,1,1)});
    erase_units({T(14,1,1)});
    check_row(Q(17,32,1),{b,j});
    cout<<"PASS restrictions on the marked Moore obstruction"<<endl;
    List fixed{a,b,d,e,f,g,j};
    int p=Y(16,256,1),q=Y(17,2,1),r=Y(17,4,1),s=Y(17,8,1);
    int t=Y(20,1),v=Y(18,4,1);
    List O{t,v,Y(18,1,1),Y(18,2,1)};
    append(O,199,17,19);erase(O,s);
    int i=X(16,8),k=X(14,2,1),l=X(17,2),w=X(18,4);
    List A{i,k,l,w};
    I.insert(I.end(),A.begin(),A.end());
    direct(I,O);
    for(int y:O){
        assert(entry(i,y)==(y==p?one:zero));
        assert(entry(k,y)==(y==q||y==r?one:zero));
        assert(entry(l,y)==(y==r?one:zero));
        assert(entry(w,y)==(y==t||y==v?one:zero));
    }
    // Fixed inputs occur together. Other inputs are unrestricted.
    auto test=[&](List source){
        auto row=[&](int y){Row z;for(int x:source)plus_in(z,entry(x,y));return z;};
        for(int y:O)if(y!=p&&y!=q&&y!=r&&y!=t&&y!=v)assert(row(y)==zero);
        assert(row(t)==row(v));
    };
    test(fixed);
    for(int x:I)if(!count(fixed.begin(),fixed.end(),x))test({x});
    // One remaining unit can be supplied by a separate incoming class.
    int z=X(15,64,1);
    for(int y:O)assert(!h(s,y));
    O.push_back(s);direct({z},O);
    for(int y:O)assert(entry(z,y)==(y==s?one:zero));
    cout<<"PASS simultaneous four tests on the coextension"<<endl;
}
