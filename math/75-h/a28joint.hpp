// K is the marked fibre. The starred block has physical grade s+2.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto u=[](int n,int s,Id mask,int star=0){
        int j=s+2*star;
        int x=P.index(n,j,countr_zero(mask)+star*P.nn[n][j]);
        assert(has_single_bit(mask)&&P.stable[x]==star);
        return x;
    };
    auto Y=[&](int s,Id m,int k=0){return u(199,s,m,k);};
    auto X=[&](int s,Id m,int k=0){return u(200,s,m,k);};
    auto Q=[&](int s,Id m,int k=0){return u(192,s,m,k);};
    int a=X(16,1), b=X(17,1), d=X(18,4), f=X(14,2,1), g=X(15,64,1);
    int j=X(17,2), k=X(17,16), l=X(17,64);
    int i1=Q(18,1), i2=Q(18,2), i8=Q(18,8), i16=Q(18,16), i8s=Q(16,8,1);
    int e=Y(19,8), o=Y(20,1);
    int m=Y(17,1,1), n=Y(17,2,1), p=Y(17,4,1), q=Y(17,8,1);
    int r=Y(18,1,1), s=Y(18,2,1), w=Y(18,4,1);
    List I{a,b,d,f,g,j,k,l};
    append(I,192,18,19);
    List T{o,r,s,w};
    append(T,199,16,19);
    ac(I);direct(I,T);
    Row t0=t.entry(a,m), t1=t.entry(f,q);
    auto row=[&](int x,int y)->Row{
        if(x==a&&(y==m||y==n||y==q))return t0;
        if(x==f&&y==q)return t1;
        bool bit=false;
        if(x==a||x==i1)bit=y==e||y==o||y==r;
        if(x==b)bit=y==m||y==n||y==q;
        if(x==d)bit=y==o||y==w;
        if(x==f||x==i8s)bit=y==n||y==p;
        if(x==g||x==l)bit=y==q;
        if(x==j)bit=y==p;
        if(x==k)bit=y==p||y==q;
        if(x==i2)bit=y==w;
        if(x==i8||x==i16)bit=y==o;
        return bit?one:zero;
    };
    for(int x:I)for(int y:T)assert(t.entry(x,y)==row(x,y));
    cout<<"PASS joint comparison through 19 and four terminal tests at 20"<<endl;
    // Cancel for a1=a2 and a1+a8+a16=0. This also checks the
    // two short corrections whose leading unit does not lift through 22.
    for(int y:T){
        auto sum=[&](List L){
            Row v;
            for(int x:L)plus_in(v,t.entry(x,y));
            return v;
        };
        Row v=sum({i1,i2,i8,a,d});
        if(t.entry(b,y)==one)plus_in(v,t0);
        assert(v.empty()&&sum({i8,i16}).empty());
        v=sum({i8s,f});
        if(t.entry(g,y)==one)plus_in(v,t1);
        assert(v.empty()&&sum({j,k,g}).empty()&&sum({l,g}).empty());
    }
    cout<<"PASS both cancellations and the extra short directions at 17"<<endl;
}
