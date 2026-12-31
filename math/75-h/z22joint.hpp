// Compare all corrections to the symbol in filtration 22.
void check(const Computation& c){
    using namespace sigma;
    using namespace trans13;
    MatrixTest m{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto W=[](int s,Id b){return cell(202,s,b);};
    auto has=[](const List& l,int i){return find(l.begin(),l.end(),i)!=l.end();};
    int z=Z(22,2), y=X(34,2), a=X(30,1);
    List J{z};append(J,201,23,33);
    vector<pair<int,int>> piv{
        {X(26,1),Z(23,1)},{X(26,4),Z(23,4)},{X(26,8),Z(23,16)},
        {X(27,1),Z(24,4)},{X(27,4),Z(24,2)},{X(27,8),Z(25,16)},
        {X(27,32),Z(25,2)},{X(28,1),Z(25,1)},{X(28,8),Z(25,8)},
        {X(28,2),Z(26,1)},{X(30,4),Z(23,8)},{X(29,8),Z(27,1)},
        {X(29,16),Z(26,2)},{X(30,16),Z(27,8)},{X(30,64),Z(28,8)},
        {X(31,2),Z(29,1)},{X(32,1),Z(30,1)}
    };
    List T{a,y},V;
    for(auto [t,i]:piv){
        assert(!has(V,i)&&has(J,i));
        V.push_back(i);
        if(t!=X(26,8)&&t!=X(27,32))T.push_back(t);
    }
    ac(T);
    List I,S,M;
    for(int i:J)for(int t:T)if(h(i,t)){
        assert(h(i,t)<=2);
        if(!has(I,i))I.push_back(i);
        if(h(i,t)==2)for(int j=0;j<int(P.cells.size());j++)
            if(h(i,j)&&h(j,t)&&!has(M,j))M.push_back(j);
    }
    for(int i:I)if(!has(M,i))S.push_back(i);
    ac(S);ac(M);
    List F{Z(23,2),Z(23,32),Z(24,1),Z(24,8),Z(25,4),Z(25,32),Z(27,4)};
    assert(I.size()==1+V.size()+F.size()&&has(S,z));
    for(int i:V)assert(has(I,i)&&!has(F,i));
    for(int i:F)assert(has(I,i));
    List B{X(26,8),X(27,16),X(27,32),X(28,4),X(29,4),X(31,1)};
    for(int i:M)assert(has(B,i)||has(I,i));
    for(int i:B)assert(has(M,i));
    assert(has(S,Z(23,4))&&has(S,Z(23,16)));
    for(int i:I){
        assert(m.entry(i,X(26,1))==(i==Z(23,1)?one:zero));
        assert(m.entry(i,X(26,4))==((i==z||i==Z(23,4))?one:zero));
        assert(m.entry(i,X(26,8))==(i==Z(23,16)?one:zero));
        if(i!=Z(23,4)&&i!=Z(23,16))assert(m.entry(i,a).empty());
        for(int t:B)if(t!=X(27,32)&&t!=X(26,8)&&i!=Z(23,16))
            assert(m.entry(i,t)==((t!=X(29,4)&&(i==z||i==Z(23,4)))?one:zero));
    }
    for(int t:T)assert(m.entry(X(27,32),t).empty());
    List carry{X(27,16),X(28,4),X(31,1)};
    for(int i:carry)assert(m.entry(i,a).empty());
    auto entry=[&](int i,int t){
        Row r=m.entry(i,t);
        if(i==z)for(int j:carry)plus_in(r,m.entry(j,t));
        return r;
    };
    for(auto [t,i]:piv){
        assert(entry(i,t)==one);
        for(auto [u,j]:piv){
            if(i==j)break;
            assert(entry(i,u).empty());
        }
    }
    cout<<"PASS three carries and 17 successive unit entries"<<endl;
    // A connecting column with bit 2 at grade 23.
    int p=W(18,1),q=W(19,16),r=W(20,1);
    List L{p,q,r},O;append(O,201,19,23);
    direct(L,O);ac(L);
    Row k=m.entry(p,Z(22,2));
    for(int t:O){
        if(t==Z(23,8)||t==Z(23,32))continue;
        Row g=m.entry(p,t);plus_in(g,m.entry(q,t));
        if(t==Z(22,2)||t==Z(22,8)){
            assert(g==k&&m.entry(r,t)==one);
        }else assert(g==(t==Z(23,2)?one:zero)&&m.entry(r,t)==zero);
    }
    cout<<"PASS connecting correction at Z23[2]"<<endl;
    Expansion E(c);
    // Evaluate each remaining free column by forward substitution.
    for(int b:F)if(b!=Z(23,2)){
        vector<pair<int,Poly>> v{{b,Poly{Row{}}}};
        auto eval=[&](int t){
            Poly ans;
            for(auto& [i,w]:v)if(!w.empty())
                ans=sum(ans,product(w,E.row(entry(i,t),true)));
            return ans;
        };
        for(auto [t,i]:piv)v.emplace_back(i,eval(t));
        assert(eval(y).empty());
    }
    cout<<"PASS all six remaining changes cancel on X34[2]"<<endl;
}
