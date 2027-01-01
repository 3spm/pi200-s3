// Include sigma_common.hpp first, in compat.py's ordinary placement.
void er18(const Computation& c) {
    using namespace sigma;
    const MatrixTest m{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto W=[](int s,Id b){return cell(202,s,b);};
    List S;
    append(S,200,13,18);
    erase(S,X(13,8));
    const int u=X(14,64),v=X(14,2),w=X(15,128);
    const int e=Y(16,256),f=Y(17,2),g=Y(18,64);
    direct(S,{e,f,g});
    for(int i:S){
        assert(!h(i,u)&&!h(i,v)&&!h(i,w));
        assert(m.entry(i,e)==(i==u?one:zero));
        assert(m.entry(i,f)==(i==u||i==v?one:zero));
        assert(m.entry(i,g)==(i==w?one:zero));
    }
    erase(S,u);erase(S,v);erase(S,w);
    const int a=X(13,1),b=X(13,2),d=X(13,32),p=W(12,4),q=W(13,2),t=W(14,2),k=X(17,16);
    List B=S;
    B.insert(B.end(),{p,q,t});
    List T;
    append(T,201,12,18);
    erase(T,Z(18,32));erase(T,Z(18,64));
    direct(B,T);
    const Row r=m.entry(d,Z(17,1));
    Row rp=r;plus_in(rp,one);
    for(int i:B){
        for(int j:T){
            if(j==Z(17,4)||j==Z(18,4)||j==Z(18,8)||j==Z(18,16))continue;
            Row v;
            if(j==Z(14,64))v=(i==b||i==d||i==p?one:zero);
            if(j==Z(15,8)||j==Z(16,8))v=(i==a||i==p||i==q?one:zero);
            if(j==Z(17,1)||j==Z(18,2))v=(i==a||i==q?one:i==d?r:i==p?rp:zero);
            if(j==Z(18,128))v=(i==k?one:zero);
            assert(m.entry(i,j)==v);
        }
        Row z=m.entry(i,Z(18,4));plus_in(z,m.entry(i,Z(18,8)));
        assert(z==(i==a||i==p||i==q?one:zero));
    }
    assert(m.entry(t,Z(17,4))==one);
    for(int j:P.group[201][18])assert(!h(Z(17,1),j));
    const int n=W(13,1),l=W(15,1),o=W(16,2);
    T.push_back(Z(18,32));
    direct({n,t,l},T);
    for(int i:{n,t,l}){
        for(int j:T){
            if(j==Z(17,4)||j==Z(18,4)||j==Z(18,8)||j==Z(18,16))continue;
            assert(m.entry(i,j)==(j==Z(18,32)&&i==n?one:zero));
        }
        assert(m.entry(i,Z(18,4))==m.entry(i,Z(18,8)));
    }
    assert(!h(l,Z(17,4))&&!h(l,Z(18,4))&&!h(l,Z(18,8)));
    assert(m.entry(l,Z(18,16))==one);
    T.push_back(Z(18,64));
    direct({o},T);
    for(int j:T)assert(m.entry(o,j)==(j==Z(18,64)?one:zero));
    // Higher-start subcase.
    List L;
    append(L,200,14,21);erase(L,u);erase(L,v);erase(L,w);
    const int A=Y(17,8),C=Y(20,4);
    direct(L,{A,C});
    const Row s=m.entry(X(15,64),C);
    for(int i:L){
        Row z=m.entry(i,A);assert(z==one||z==zero);
        assert(m.entry(i,C)==(i==k?one:z==one?s:zero));
    }
    const int H=Y(19,8),J=Y(21,4),K=Y(20,1),R=Z(19,8),V=Z(19,16);
    List U;
    append(U,201,14,17);
    U.insert(U.end(),{Z(18,1),Z(18,2),Z(18,4),Z(18,8),Z(18,128),R,V,A,C,H,J,K});
    List F=L;
    F.insert(F.end(),{t,n,l,o});
    direct(F,U);
    Row a0=m.entry(X(15,64),H);plus_in(a0,m.entry(X(15,64),J));
    for(int i:L){
        Row x=m.entry(i,H);
        plus_in(x,m.entry(i,J));plus_in(x,m.entry(i,R));
        if(m.entry(i,A)==one)plus_in(x,a0);
        assert(x==(i==k?one:zero));
        assert(m.entry(i,K)==m.entry(i,V));
    }
    for(int i:{n,t,l,o})assert(!h(i,R)&&!h(i,V));
    List D;
    append(D,200,16,21);
    direct(D,{H,C});
    for(int i:D){
        assert(m.entry(i,H)==(i==X(16,1)?one:zero));
        assert(m.entry(i,C)==(i==k?one:zero));
    }
    erase(D,X(16,1));erase(D,k);
    List E;
    append(E,201,16,18);
    direct(D,E);
    for(int i:D)for(int j:E){
        bool hit=(j==Z(18,32)&&(i==X(17,2)||i==X(17,8)||i==X(17,32)))||
                 (j==Z(18,64)&&i==X(17,64));
        assert(m.entry(i,j)==(hit?one:zero));
    }
    List L15;
    append(L15,200,15,21);
    for(int i:{X(15,1),X(15,2),X(15,128)})erase(L15,i);
    direct(L15,{A});
    for(int i:L15)assert(m.entry(i,A)==(i==X(15,64)?one:zero));
    erase(L15,X(15,64));
    L15.push_back(t);
    direct(L15,{H,C,Z(17,4),Z(18,4),Z(18,8)});
    Row a3=m.entry(t,Z(18,4));Row comp=a3;plus_in(comp,one);
    for(int i:L15){
        assert(m.entry(i,H)==(i==X(16,1)?one:i==X(15,4)||i==X(15,8)?comp:zero));
        assert(m.entry(i,Z(17,4))==(i==X(16,1)||i==t?one:zero));
        assert(m.entry(i,Z(18,4))==(i==t?a3:zero));
        assert(m.entry(i,Z(18,8))==(i==t?a3:zero));
    }
    F.push_back(X(13,4));F.push_back(X(13,16));
    erase(U,C);
    U.push_back(Y(21,16));U.push_back(Y(22,16));
    direct(F,U);
    L.push_back(X(13,4));L.push_back(X(13,16));
    for(int i:L){
        Row x=m.entry(i,Y(21,16));plus_in(x,m.entry(i,Y(22,16)));
        assert(x==(i==k?one:zero));
    }
    for(int i:{X(13,4),X(13,16)}){
        assert(m.entry(i,A)==zero);
        Row x=m.entry(i,H);plus_in(x,m.entry(i,J));plus_in(x,m.entry(i,R));
        assert(x==zero&&m.entry(i,K)==m.entry(i,V));
    }
    cout<<"PASS eta normal form through Z18 and two zero tests at Z19 for starts at 14"<<endl;
}
