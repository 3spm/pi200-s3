namespace h30alpha {
using namespace sigma;
using Poly=vector<Row>;
void clean(Poly& p){
    sort(p.begin(),p.end());
    size_t k=0;
    for(size_t i=0;i<p.size();++i){
        if(k && p[k-1]==p[i])--k;
        else{
            if(k!=i)p[k]=std::move(p[i]);
            ++k;
        }
    }
    p.resize(k);
}
void add(Poly& a,const Poly& b){
    a.insert(a.end(),b.begin(),b.end());
    clean(a);
}
Poly mul(const Poly& a,const Poly& b){
    if(a==b)return a;
    Poly q;
    for(auto& v:a)for(auto& w:b){
        q.emplace_back();
        set_union(v.begin(),v.end(),w.begin(),w.end(),back_inserter(q.back()));
    }
    clean(q);
    return q;
}
// The empty monomial is 1. Expand by signed pivots, then definitions.
struct Boolean {
    const Computation& c;
    vector<const Row*> def;
    unordered_map<Id,Poly> cache;
    Boolean(const Computation& c):c(c),def(ring.monomials().size()){
        for(auto& [q,i]:ring.aliases)def.at(i)=&q;
    }
    Poly row(const Row& q){
        Poly p;
        for(Id i:q){
            auto& z=expand(i);
            p.insert(p.end(),z.begin(),z.end());
        }
        clean(p);
        return p;
    }
    const Poly& expand(Id i){
        if(cache.count(i))return cache.at(i);
        Poly p;
        if(!i)p=Poly{Row{}};
        else if(c.equations.pivots.count(i)){
            Row r=c.equations.pivots.at(i);
            assert(!r.empty() && r.back()==i);
            r.pop_back();
            for(Id j:r)assert(j<i);
            p=row(r);
        }else if(def.at(i)){
            for(Id j:*def[i])assert(j<i);
            p=row(*def[i]);
        }else{
            auto& q=ring.monomials().at(i);
            if(q==Row{i})p=Poly{Row{i}};
            else{
                p=Poly{Row{}};
                for(Id j:q){assert(j<i);p=mul(p,expand(j));}
            }
        }
        return cache.emplace(i,std::move(p)).first->second;
    }
};

void run(const Computation& c){
    MatrixTest m{c};
    auto A=[](int s,Id b=1){return cell(186,s,b);};
    auto B=[](int s,Id b=1){return cell(185,s,b);};
    auto C=[](int s,Id b=1){return cell(187,s,b);};
    auto F=[](int s,Id b=1){return cell(184,s,b);};
    auto X=[](int s,Id b=1){return cell(200,s,b);};
    auto Z=[](int s,Id b=1){return cell(201,s,b);};
    auto S=[](int s,Id b=1){return cell(193,s,b);};
    auto has=[](const List& r,int t){return find(r.begin(),r.end(),t)!=r.end();};
    auto test=[&](const List& I,int t){
        Row v;
        for(int u:I)plus_in(v,m.entry(u,t));
        return v;
    };
    auto support=[&](const List& I,const List& T){
        ac(I); direct(I,T);
        for(int t:T)for(int i:I)if(h(i,t))for(int u:I)assert(!h(t,u));
    };

    List I={A(17),A(17,2),A(17,4),A(17,64),A(18,8),A(18,16)};
    List T={B(23),B(24,4),B(22,8),B(24),A(22,4),B(23,4),B(23,2),B(24,8),
            B(23,8),A(24,2),A(23,2),A(23),A(23,4),A(23,8),A(24),A(22,8)};
    List D={A(19),A(19,8),A(20),A(21,2),A(19,16),A(20,8),A(20,4),A(21,64),
            A(21,16),C(20),C(21,4),C(20,4),C(20,16),C(20,8),C(21),A(21,8)};
    List all={A(26),B(27)},fixed;
    append(all,185,18,24);
    append(all,186,18,24);
    for(int t:all)if(!has(T,t))fixed.push_back(t);
    support(I,fixed);
    for(int u:I)assert(!h(u,B(27)));
    {
        Boolean e(c);
        List J={A(17,2),A(17,64)};
        Poly l=e.row(test(J,B(21,16))), k=e.row(test(J,A(21,16)));
        for(int t:fixed){
            Row v=test({A(17),A(17,2),A(17,4),A(18,8)},t);
            assert(e.row(v).empty());
            Poly q=e.row(test(J,t));
            add(q,mul(l,e.row(m.entry(A(18,16),t))));
            add(q,mul(k,e.row(m.entry(A(18,8),t))));
            assert(q.empty());
        }
    }
    support(D,all);
    assert(T.size()==D.size());
    for(int i=0;i<D.size();++i){
        for(int t:fixed)assert(!h(D[i],t));
        for(int j=0;j<=i;++j)assert(m.entry(D[i],T[j])==(i==j?one:zero));
    }
    m.column(A(17),201,18,12);
    m.column(A(17,2),201,18,9);
    m.column(A(17,4),201,18,48);
    m.column(A(17,64),201,18,0);

    // Three families of changes of lift.
    append(all,185,25,26);
    List J={A(21,4),A(22)};
    support(J,all);
    for(int t:all){
        assert(m.entry(J[0],t)==(t==B(25)||t==B(26,2)?one:zero));
        assert(m.entry(J[1],t)==(t==B(25)||t==B(25,4)||t==B(26,2)?one:zero));
    }
    List L={A(19,8),A(19,32),A(19,64),A(21),A(21,4),A(21,64),A(22),
            C(19,4),C(19,16),C(20,16),C(21)};
    support(L,all);
    for(int t:all)assert(test(L,t)==(t==B(26,4)?one:zero));
    List M={A(20),A(20,2),A(20,4),A(21,2),A(21,16),A(22),
            C(20),C(21,4),C(20,4),C(20,16),C(20,8),C(21)};
    support(M,all);
    // The first three columns are taken together. The next three
    // clear B24[1], B23[8], B25[1]. The last six clear the top.
    List K={B(24),B(23,8),B(25),A(24,2),A(23,2),A(23),A(23,4),A(23,8),A(24)};
    for(int i=0;i<K.size();++i){
        for(int j=0;j<=i;++j)assert(m.entry(M[i+3],K[j])==(i==j?one:zero));
    }
    for(int t:all)if(!has(K,t)){
        Row r=test({M[0],M[1],M[2]},t);
        for(int i=0;i<K.size();++i){
            bool used=(i==0 && t==B(25,4))||(i==2 && (t==B(25,4)||t==B(26,2)));
            assert(m.entry(M[i+3],t)==(used?one:zero));
            if(used)plus_in(r,test({M[0],M[1],M[2]},K[i]));
        }
        assert(r==(t==B(26,8)?one:zero));
    }
    for(auto& r:{D,J,L,M})for(int u:r)for(int t:{A(26),B(27)})assert(!h(u,t));
    for(int n:{185,186,187}){
        List q;append(q,n,22,26);
        for(int u:q)for(int t:{A(26),B(27)})assert(!h(u,t));
    }
    List U={A(25)},V;
    append(V,185,26,27);
    append(V,186,26,26);
    support(U,V);
    for(int t:V)assert(test(U,t)==(t==B(27,2)||t==A(26,32)?one:zero));

    // Successive projections on the connecting class.
    auto read=[&](List inputs,int t,List expected){
        direct(inputs,{t});
        for(int u:inputs)assert(m.entry(u,t)==(has(expected,u)?one:zero));
        for(int u:expected)assert(has(inputs,u));
    };
    List H;
    append(H,185,25,27);append(H,186,25,27);
    read(H,F(28,4),{B(25,2)});
    read(H,B(27,2),{A(25)});
    read(H,B(28),{B(25,8),A(25)});
    H={A(25,2)};
    append(H,185,26,28);append(H,186,26,28);
    read(H,F(29),{B(26,2)});
    read(H,B(29,16),{B(26),B(27),A(26)});
    H.clear();
    append(H,185,27,29);
    read(H,F(30,2),{B(27),B(27,4)});
    read(H,F(30,32),{B(27,16)});
    H={A(25,2),B(27,8)};
    append(H,185,28,30);append(H,186,26,30);
    H.erase(find(H.begin(),H.end(),A(26)));
    read(H,B(30,4),{B(28,4),A(28,8)});
    read(H,B(31,8),{A(28,8)});

    // The auxiliary Moore extension, and the late products on cones.
    U={A(27,2),C(29,2)}; V.clear();
    append(V,185,28,31); append(V,186,28,31);
    support(U,V);
    for(int t:V)assert(test(U,t).empty());
    U={A(25,2)};V.clear();
    append(U,186,26,26); U.erase(find(U.begin(),U.end(),A(26)));
    append(V,193,26,27);
    direct(U,V);
    for(int u:U)for(int t:V)assert(m.entry(u,t).empty());
    U={Z(26,2)};V={X(30)};
    append(U,193,28,29);append(V,200,27,29);
    direct(U,V);
    for(int u:U)for(int t:V){
        bool hit=t==X(29,16)&&(u==S(28,2)||u==Z(26,2));
        assert(m.entry(u,t)==(hit?one:zero));
    }
    U={B(28),B(28,2)};V={X(30)};
    append(U,185,29,29);append(V,200,29,29);append(V,185,29,29);
    direct(U,V);
    for(int u:U)for(int t:V)assert(m.entry(u,t).empty());
    cout<<"PASS Moore products at Z18[53] and Z18[9]"<<endl;
}
}
