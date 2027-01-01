namespace q38 {
void low(const Computation& c) {
    using namespace sigma;
    using trans13::Poly;
    trans13::Expansion e(c);
    const Poly unit{Row{}};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto row=[&](const List& xs,int y,int k=0) {
        Row q;
        for(int x:xs)if(h(x,y)) {
            int d=P.degree(x,y),g=P.gap(x,y);
            assert(h(x,y)==1 && g>0 && g<=max_gap);
            assert(d>=0 && d<=c.stored_width(g)&&k<alg.count[d]);
            for(const auto& [a,r]:c.operation(x,y))
                if(a==alg.base[d]+k)plus_in(q,r);
        }
        return e.substitute(e.row(q,false));
    };
    using trans13::sum;
    using trans13::product;
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto W=[](int s,Id b){return cell(202,s,b);};
    auto N=[](int s,Id b){return cell(204,s,b);};
    auto A=[](int s,Id b){return cell(205,s,b);};
    auto m=[&](int i,int j){return row({i},j);};
    List a{X(13,2),X(13,4),X(13,32)},b;
    append(b,200,14,22);
    List f=a; f.insert(f.end(),b.begin(),b.end());
    const int u=X(14,64),v=X(14,2),w=X(15,128);
    direct(f,{Y(16,256),Y(17,2),Y(18,64)});
    for(int i:f){
        for(int j:{u,v,w})assert(!h(i,j));
        assert(m(i,Y(16,256))==(i==u?unit:Poly{}));
        assert(m(i,Y(17,2))==(i==u||i==v?unit:Poly{}));
        assert(m(i,Y(18,64))==(i==w?unit:Poly{}));
    }
    for(int i:{u,v,w}){erase(f,i);erase(b,i);}
    List aux{W(13,1),W(14,2),W(15,1),W(16,2)};
    f.insert(f.end(),aux.begin(),aux.end());
    List z; append(z,201,13,17);
    z.insert(z.end(),{Z(18,1),Z(18,2),Z(18,4),Z(18,8),Z(18,128),Z(19,8),Z(19,16),
                       Y(17,8),Y(20,1),Y(20,4)});
    direct(f,z);
    auto gamma=m(X(13,32),Z(17,1));
    for(int i:f){
        for(int j:z){
            if(P.cells[j].n!=201||j==Z(17,4)||j==Z(18,4)||j==Z(18,8)||
               j==Z(19,8)||j==Z(19,16))continue;
            Poly expected;
            if(j==Z(14,64)&&(i==X(13,2)||i==X(13,32)))expected=unit;
            if((j==Z(17,1)||j==Z(18,2))&&i==X(13,32))expected=gamma;
            if(j==Z(18,128)&&i==X(17,16))expected=unit;
            assert(m(i,j)==expected);
        }
        assert(m(i,Z(18,4))==m(i,Z(18,8)));
    }
    assert(m(W(14,2),Z(17,4))==unit);
    for(int i:aux)for(int j:{Z(19,8),Z(19,16)})assert(m(i,j).empty());
    const Poly s=m(X(15,64),Y(20,4));
    for(int i:b){
        assert(m(i,Y(20,1))==m(i,Z(19,16)));
        assert(sum(m(i,Y(20,4)),m(i,Z(18,128)))==product(s,m(i,Y(17,8))));
    }
    auto test=[&](const List& sources,const List& targets) {
        Poly r;
        for(int j:targets)r=sum(r,row(sources,j));
        return r;
    };
    assert(row(a,Y(17,8)).empty());
    Poly q=test(a,{Y(20,1),Z(19,16)}),d=row(a,Y(20,4));
    const Poly delta=m(A(14,1),A(18,2));
    assert(sum(d,q)==sum(sum(unit,gamma),delta));
    cout<<"PASS mask 38, d+q=1+gamma+delta"<<endl;

    // On the coextension of nu the bottom-to-top reading uses xi_2^2.
    const int p=A(14,1),r=A(17,1);
    direct(f,{p,r});
    for(int i:f){
        assert(bool(h(i,p))==(i==X(13,2)));
        assert(bool(h(i,r))==(i==W(13,1)));
    }
    assert(row({X(13,2)},p,2)==unit&&m(W(13,1),r).empty());
    List I{Z(18,128)};append(I,201,19,23);
    List K,G;append(K,205,12,21);
    for(int i:K)for(int x:f)if(h(x,i)){G.push_back(i);break;}
    for(int j:{p,r}){
        assert(count(G.begin(),G.end(),j)==1);
        for(int i:G)assert(!h(i,j));
    }
    for(int j=18;j<=21;++j)for(int i:P.group[205][j])
        assert(count(G.begin(),G.end(),i)==1);
    List R{N(18,1),N(22,2),N(22,16),X(23,16)};
    List L0=I;L0.insert(L0.end(),G.begin(),G.end());direct(L0,R);
    for(int i:G)assert(test({i},R)==(i==p?sum(q,gamma):i==r?unit:Poly{}));
    for(int i:I)assert(test({i},R)==(i==Z(19,8)||i==Z(19,16)?unit:Poly{}));
    cout<<"PASS canonical nu coextension forces z19,8=gamma"<<endl;
}
}
