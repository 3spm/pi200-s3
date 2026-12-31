#include "sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto S=[](int n,int s,Id b){
        assert(has_single_bit(b));
#ifdef STABLE_INPUT19
        return cell(n,s,b);
#else
        return P.index(n+4,s+3,P.nn[n+4][s+3]+countr_zero(b));
#endif
    };
    auto T=[&](int s,Id b){return S(195,s,b);};
    auto U=[&](int s,Id b){return S(196,s,b);};
    auto block=[](int n,int a,int b,bool stable=true){
        List v;
        for(int s=a;s<=b;s++){
#ifdef STABLE_INPUT19
            append(v,n,s,s);
#else
            for(int x:P.group[n+(stable?4:0)][s+(stable?3:0)])
                if(bool(P.stable[x])==stable)v.push_back(x);
#endif
        }
        return v;
    };
    auto plus=[](List x,const List& y){x.insert(x.end(),y.begin(),y.end());return x;};
    auto contains=[](const List& v,int x){return find(v.begin(),v.end(),x)!=v.end();};
    auto projection=[&](const List& I,const List& O){
        direct(I,O);
        for(int x:I)for(int y:O)if(h(x,y)){
            for(int u:I)assert(!h(u,x));
            for(int v:O)assert(!h(v,x));
        }
    };
    // Three scalar components of the stable change of coordinates.
    auto arrow=[&](int x,int y,List left,List right){
        assert(!h(x,y));
        int n=P.cells[x].n,m=P.cells[y].n,s=P.cells[x].s+1;
        for(int k=n;k<=m;k++)for(int z:P.group[k][s]){
#ifndef STABLE_INPUT19
            if(!P.stable[z])continue;
#endif
            assert(bool(h(x,z))==contains(left,z));
            assert(bool(h(z,y))==contains(right,z));
        }
        auto single=[&](int x,int y){
            assert(t.entry(x,y)==one);
            if(P.degree(x,y)==3)assert(t.entry(x,y,1)==zero);
        };
        for(int z:left)single(x,z);
        for(int z:right)single(z,y);
    };
    List D{T(21,1),T(21,2),T(21,4)};
    List A{T(20,1)};
    List E=A;
#ifdef STABLE_INPUT19
    A.push_back(T(20,4));
#else
    E.push_back(T(20,4));
#endif
    for(int y:{D[0],D[1]}){
        arrow(T(19,2),y,{T(20,4)},{});
        List right;
        if(y==D[1])right.push_back(S(194,20,4));
        arrow(S(193,19,4),y,A,right);
    }
    for(int x:E)arrow(x,U(22,2),E.size()==2?List{T(21,16)}:List{},{T(21,4)});
    cout<<"PASS three stable change-of-coordinate projections"<<endl;
#ifndef STABLE_INPUT19
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    int x=X(19,16);
    List I=plus({x},block(200,20,24,false));
    List M=plus({U(15,16)},block(196,16,20));
    List test=plus({T(19,4),T(20,1)},D);
    List ordinary{Y(24,4),Y(24,16),Y(25,8)};
    List out=plus(test,ordinary);
    ac(out);
    projection(plus(I,M),out);
    for(int z:plus({T(19,4)},block(195,20,20)))
        for(int w:test)assert(!h(z,w));
    for(int i:I)for(int z:block(195,16,19))if(h(i,z))
        assert(i==x && z==T(19,4));
    for(int i:M)for(int z:block(195,16,19))if(h(i,z))
        assert((i==U(15,16) && z==T(19,4)) ||
               ((i==U(15,16)||i==U(16,2))&&z==T(18,8)));
    auto row=[&](int i,List tests){
        Row r;
        for(int y:tests)plus_in(r,t.entry(i,y));
        return r;
    };
    for(int i:plus(I,M))if(i!=x){
        assert(row(i,plus({T(19,4),T(20,1)},ordinary))==
               (contains({X(20,8),X(21,32)},i)?one:zero));
        assert(t.entry(i,T(21,1))==zero);
        assert(row(i,{T(21,2),T(21,4),Y(24,16)})==
               (contains({X(20,4),X(21,2),X(22,8)},i)?one:zero));
    }
    cout<<"PASS simultaneous mixed projections on all ordinary and stable inputs"<<endl;
    List N=plus({S(192,19,1)},block(192,20,20));
    N=plus(N,block(196,19,20));
    projection(N,D);
    for(int i:N)for(int z:D)assert(t.entry(i,z)==zero);
    assert(t.entry(N[0],T(20,16))==one);
    // The same entry as B on a shorter operation degree than the original projective test.
    int q=cell(191,18,1),r=S(190,20,2);
    assert(h(q,r)==1 && P.degree(q,r)==4);
    assert(t.entry(x,T(21,1))==t.entry(q,r));
    cout<<"PASS partial multiple and second reading of the B coefficient"<<endl;
#endif
}
