#include "sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto S=[](int n,int s,Id b){
        assert(has_single_bit(b));
#ifdef GAUGE_STABLE
        return cell(n,s,b);
#else
        return P.index(n+4,s+3,P.nn[n+4][s+3]+countr_zero(b));
#endif
    };
    auto T=[&](int s,Id b){return S(195,s,b);};
    auto block=[](int n,int a,int b,bool stable=true){
        List v;
        for(int s=a;s<=b;s++){
#ifdef GAUGE_STABLE
            append(v,n,s,s);
#else
            for(int x:P.group[n+(stable?4:0)][s+(stable?3:0)])
                if(bool(P.stable[x])==stable)v.push_back(x);
#endif
        }
        return v;
    };
    auto has=[](const List& v,int x){return find(v.begin(),v.end(),x)!=v.end();};
#ifndef GAUGE_STABLE
    int dest=T(21,1);
    auto src=cell(200,19,16);
    List I=block(200,20,23,false);
    I.push_back(src);
    for(int s:block(196,16,20))I.push_back(s);
    for(int z:I){
        assert(h(z,dest)<=1);
        if(z!=src)assert(t.entry(z,dest)==zero);
        if(h(z,dest))for(int u:I)assert(!h(u,z));
    }
    for(int z:I){
        if(!P.stable[z])for(int w:block(195,16,19))
            if(h(z,w))assert(z==src&&w==T(19,4));
        assert(!h(z,T(20,2)));
    }
    // All possible incoming operations into the retracted coordinate.
    for(int n=194;n<=196;n++)for(int z:block(n,n==194?20:19,20))assert(!h(z,dest));
    assert(!h(T(19,4),T(20,2)));
    cout<<"PASS mixed reading and the terminal projection"<<endl;

    auto test=[&](int x,int y,int j=0){
        assert(!h(x,dest));
        for(int n=P.cells[x].n-4;n<=195;++n)for(int z:block(n,20,20)){
            assert(!h(z,dest));
            if(!h(x,z))continue;
            assert(z==y || (x==S(193,19,8)&&z==T(20,32)));
        }
        assert(t.entry(x,y,j)==one);
    };
    test(T(19,2),T(20,4));
    test(T(19,4),T(20,32));
    test(S(193,19,4),T(20,1));
    test(S(193,19,16),T(20,8),1);
    test(S(194,19,4),T(20,16));
    test(S(193,19,8),S(194,20,8));
    int x=T(18,1);
    for(int y:block(195,19,19))
        assert(t.entry(x,y)==(y==T(19,4)?one:zero));
    for(int y:block(194,20,20))if(h(x,y))assert(y==S(194,20,8));
    assert(!h(x,T(20,2))&&!h(x,dest));
    cout<<"PASS one-step comparisons and Sq1 detecting the two-step change"<<endl;
#endif
#ifndef GAUGE_LOW
    // The stable fourth coordinate, including changes after a third scalar.
    auto a=S(201,18,1),v=S(200,21,1),y=S(200,22,2);
    for(int z:block(201,18,20)){
        assert(h(z,y)<=1);
        if(z!=a)assert(!h(z,y));
        if(z!=a)for(int w:block(200,21,21))assert(!h(z,w));        if(z==a){
            for(int w:block(200,19,20))assert(!h(a,w));
            for(int w:block(200,21,21))
                if(w!=v)assert(h(a,w)<=1 && t.entry(a,w)==zero);
        }
    }
    int u=S(200,20,1);
    assert(!h(u,y));
    for(int w:block(200,21,21)){
        assert(!h(w,y));
        assert(t.entry(u,w)==(w==v?one:zero));
    }
    cout<<"PASS stable fourth coordinate with no change from the third"<<endl;
#ifdef GAUGE_HIGH
    assert(t.entry(src,dest)==t.entry(a,y));
    assert(t.entry(src,dest)==t.entry(cell(191,18,1),S(190,20,2)));
    cout<<"PASS B equals the stable fourth scalar"<<endl;
#endif
#endif
}
