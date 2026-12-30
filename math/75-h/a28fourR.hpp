#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto u=[](int n,int s,Id m,int k=0){
        int j=s+2*k;
        int x=P.index(n,j,countr_zero(m)+k*P.nn[n][j]);
        assert(has_single_bit(m)&&P.stable[x]==k);
        return x;
    };
    auto Q=[&](int s,Id m,int k=0){return u(192,s,m,k);};
    auto A=[&](int s,Id m){return u(191,s,m,1);};
    auto pure=[](List &I,int n,int a,int b){
        for(int s=a;s<=b;s++)for(int x:P.group[n][s])if(!P.stable[x])I.push_back(x);
    };
    // Here Q(18,1) denotes the old 15 and Q(18,8) denotes 348.
    int p=u(193,14,2), v=u(189,16,16), z=u(193,16,1), b=u(185,17,1);
    int i=Q(18,1), j=Q(18,8), k=Q(19,4), l=Q(19,32), o=Q(20,1);
    List I{p,v,z},T{o};
    pure(I,189,17,19);pure(T,192,15,19);
    erase(T,Q(19,16));
    direct(I,T);
    for(int y:T){
        Row w=t.entry(p,y);plus_in(w,t.entry(v,y));
        if(y==o){plus_in(w,t.entry(p,i));plus_in(w,t.entry(v,i));}
        if(y!=i&&y!=j&&y!=k&&y!=l)assert(w.empty());
        for(int x:I)if(x!=p&&x!=v){
            bool bit=x==z&&y==j||x==u(189,18,4)&&y==l||x==u(189,18,2)&&y==k;
            assert(t.entry(x,y)==(bit?one:zero));
        }
    }
    assert(!h(Q(19,16),o));
    assert(!h(u(189,18,4),u(189,18,2)));
    for(int y:P.group[184][19])if(!P.stable[y])assert(t.entry(b,y)==zero);
    cout<<"PASS initial projection"<<endl;
    // The lift of B17[1] exists through 19. Read the common
    // symbol of the difference on Q19[4] after cancellation at 18.
    I={b};T={k};
    pure(I,185,18,18);pure(T,192,18,18);
    direct(I,T);
    List J{p,v,z};pure(J,189,17,18);J.insert(J.end(),I.begin(),I.end());
    pure(T,192,15,17);
    direct(J,T);
    for(int x:I)for(int y:T){
        Row q=t.entry(x,y);
        assert(q==(x==b&&y==i?one:zero));
    }
    cout<<"PASS sigma comparison"<<endl;
    // R on the specified pinched class, in this same basis.
    I={i,Q(19,16)};T.clear();
    pure(I,192,20,21);
    for(int s=20;s<=23;s++)for(int x:P.group[191][s])
        if(P.stable[x]&&(s<22||s==22&&x!=A(20,32)||x==A(21,1)))T.push_back(x);
    direct(I,T);
    for(int x:I)for(int y:T)
        assert(t.entry(x,y)==((x==i||x==o)&&y==A(20,16)?one:zero));
    for(int x:{A(20,32),Q(18,1,1),Q(18,2,1),Q(19,1,1)})assert(!h(x,A(21,1)));
    for(int x:P.group[191][22])if(P.stable[x])for(Id m:{1,2})
        assert(t.entry(Q(18,m,1),x)==(m==1&&x==A(20,32)?one:zero));
    for(int x:P.group[191][23])if(P.stable[x]){
        assert(t.entry(Q(18,2,1),x)==(x==A(21,4)?one:zero));
        assert(t.entry(Q(19,1,1),x)==(x==A(21,4)||x==A(21,2)?one:zero));
    }
    cout<<"PASS R image and corrections"<<endl;
}
