namespace fz {
using namespace beta_poly;
void late(const Computation &c,Check &e){
    MatrixTest t{c};
    int q=st(193,19,1),r=st(193,20,1),u=st(193,20,2);
    int j=U(23,4),d=st(192,22,2),w=st(192,23,1);
    List I{Z(19,8),Z(19,16),q},O{X(23,2),X(23,16),U(19,16),X(24,4),X(24,1),j,d,w};
    insert(I,block(201,20,25,false));
    for(int x:block(201,20,25,true))if(x!=V(17,1)&&x!=V(17,2))I.push_back(x);
    insert(I,block(197,23,25,true));
    direct(I,O);
    List A,B;
    for(int x:I)for(int k:O)if(h(x,k)){A.push_back(x);B.push_back(k);}
    for(int i:B)for(int y:A)assert(!h(i,y));
    for(int x:I){
        assert(t.entry(x,d)==(x==u?sigma::one:zero));
        assert(t.entry(x,w)==(x==r?sigma::one:zero));
        if(P.stable[x]&&P.cells[x].n==201)assert(!h(x,j));
    }
    auto get=[&](int x,int k){return e.sum(t.entry(x,k));};
    Poly rho=get(Z(22,1),j),tau=get(Z(21,1),j);
    auto row=[&](int x){
        Poly p=get(x,j);
        add(p,mul(rho,get(x,X(24,1))));
        add(p,mul(tau,get(x,X(24,4))));
        return p;
    };
    for(int x:I)if(x!=q&&x!=r&&x!=Z(19,8)&&x!=Z(19,16)&&x!=Z(20,8)&&x!=Z(20,16)){
        if(x==Z(20,1)||x==Z(20,4))assert(row(x)==row(Z(20,1)));
        else assert(row(x).empty());
    }
    Poly alpha=get(Z(19,8),X(23,16)),p=get(V(18,1),U(21,16));
    Poly a=row(Z(19,8)),b=row(Z(19,16));
    add(a,mul(alpha,row(Z(20,8))));
    add(b,row(Z(20,16)));
    add(a,mul(alpha,b));
    assert(a==mul(alpha,p));
    add(b,row(q));
    cout<<"PASS joint test at 23, residual size "<<b.size()<<endl;
    Poly B0=e.sum(Row{494606,45529,45530,45613});
    Poly C0=e.sum(Row{42196,42563,42856,42974,45499});
    assert(e.discrepancy(1673047)==p);
    Poly j0=mul(B0,C0);
    add(j0,beta_poly::one);
    assert(e.discrepancy(1420647)==j0);
    add(b,beta_poly::one);add(b,B0);add(b,mul(p,e.discrepancy(218036)));
    assert(e.discrepancy(1145588)==b);
    cout<<"PASS residual at 23 by Boolean pivot discrepancies"<<endl;
}
}
