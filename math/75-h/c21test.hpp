// This test runs after in21, in exactly the same signed placement.
void c21test(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    trans13::Expansion e(c);
    auto X=[](int s,Id m){return cell(200,s,m);};
    auto Y=[](int s,Id m){return cell(199,s,m);};
    auto Z=[](int s,Id m){return cell(201,s,m);};
    List I{Z(12,2)};append(I,201,13,20);
    List B{X(13,2),X(13,4),X(13,32),X(14,4),X(14,8),X(14,32)};
    append(B,200,15,20);
    // The two ordinary obstructions remove the two extra columns at 14.
    List ordinary{X(13,2),X(13,4),X(13,32)};append(ordinary,200,14,20);
    direct(ordinary,{Y(16,256),Y(17,2)});
    for(int x:ordinary){
        assert(t.entry(x,Y(16,256))==(x==X(14,64)?one:zero));
        assert(t.entry(x,Y(17,2))==(x==X(14,2)||x==X(14,64)?one:zero));
        for(int y:P.group[200][14])assert(!h(x,y));
    }
    for(int x:I)for(int s=13;s<=15;++s)for(int y:P.group[200][s])assert(!h(x,y));
    cout<<"PASS the two preliminary ordinary tests and fixed low coordinates"<<endl;
    List all=I;all.insert(all.end(),B.begin(),B.end());
    List F{X(19,1),X(19,8),X(21,32),Y(19,8),Y(21,16)};
    List O=F;
    for(int y:{X(16,4),X(17,2),X(17,4),Y(17,8),Y(18,64)})O.push_back(y);
    direct(all,O);
    auto sum=[&](List U,List D){
        Row q;
        for(int x:U)for(int y:D)plus_in(q,t.entry(x,y));
        return c.equations.reduce(q);
    };
    for(int x:B){
        bool a=x==X(13,2)||x==X(13,32);
        assert(t.entry(x,X(16,4)).empty());
        assert(t.entry(x,X(17,2))==(x==X(15,4)?one:zero));
        assert(t.entry(x,X(17,4))==(a?one:zero));
        assert(t.entry(x,Y(17,8))==(a||x==X(15,64)?one:zero));
        assert(t.entry(x,Y(18,64))==(x==X(15,128)?one:zero));
        if(!a&&x!=X(15,4)&&x!=X(15,64)&&x!=X(15,128))assert(sum({x},F).empty());
    }
    for(int x:I)for(int y:{Y(17,8),Y(18,64),Y(19,8),Y(21,16)})assert(!h(x,y));
    assert(sum({X(15,4),Z(15,1)},F).empty());
    List M{X(13,32),X(15,64),Z(14,8),Z(15,1)};
    assert(sum(M,{X(19,1)}).empty());
    // The other four rows on M sum to zero by check32 and the two readings of q.
    List C{X(13,2),X(13,4),X(13,32)};
    List early;append(early,199,14,18);direct(C,early);
    for(int y:early)assert(sum(C,{y}).empty());
    for(int x:C)for(int s=14;s<=15;++s)for(int y:P.group[200][s])assert(!h(x,y));
    cout<<"PASS all bottom and top corrections for the double at 21"<<endl;
    Row theta=sum(C,F);
    auto u=cell(210,15,1),v=cell(210,19,2),w=cell(205,14,1),z=cell(208,18,1);
    assert(h(u,v)==1&&h(w,z)==1);
    assert(t.entry(u,v)==Row{217346}&&t.entry(w,z)==Row{219285});
    assert(theta.size()==2175);
    map<Id,set<Row>> pending;
    auto add=[&](Row r){
        sort(r.begin(),r.end());
        r.erase(unique(r.begin(),r.end()),r.end());
        if(!r.empty()&&!r.front())r.erase(r.begin());
        Id top=0;
        for(Id i:r)if(!e.variable(i)||c.equations.pivots.count(i))top=i;
        auto& terms=pending[top];
        if(!terms.erase(r))terms.insert(std::move(r));
    };
    auto times=[&](const Row& q,const Row& m){
        for(Id i:q){
            Row r=m;r.push_back(i);add(r);
        }
    };
    auto relation=[&](Id i,const Row& m){
        assert(!e.variable(i)&&c.equations.pivots.count(i));
        times(Row{i},m);
        if(e.def.at(i))times(*e.def.at(i),m);
        else{
            Row r=m;
            for(Id j:e.factors.at(i))r.push_back(j);
            add(r);
        }
    };
    times(theta,{});
    times(Row{217346,219285},{});
    for(Id i:Row{275410,275411,322814,461351,479451,568732,747618})relation(i,{});
    auto verify=[&](){
        size_t steps=0;
        while(!pending.empty() && pending.rbegin()->first){
            auto it=prev(pending.end());Id i=it->first;
            auto terms=std::move(it->second);pending.erase(it);
            if(terms.empty())continue;
            ++steps;
            bool monomial=false;
            Row q;
            if(c.equations.pivots.count(i)){
                q=c.equations.pivots.at(i);assert(q.back()==i);q.pop_back();
            }else if(e.def.at(i))q=*e.def.at(i);
            else{monomial=true;q=e.factors.at(i);}
            for(Id j:q)assert(j<i);
            for(auto m:terms){
                m.erase(find(m.begin(),m.end(),i));
                if(!monomial)times(q,m);
                else{
                    m.insert(m.end(),q.begin(),q.end());
                    add(m);
                }
            }
        }
        assert(pending[0].empty());
        pending.clear();
        return steps;
    };
    auto steps=verify();
    assert(steps==983);
    cout<<"PASS double at 21 reduces to v217346 + v219285 in "<<steps<<" expansions"<<endl;
    // This scalar reads an incoming coordinate before changing the lift.
    assert(h(Z(13,2),X(19,4))==1);
    assert(t.entry(Z(13,2),X(19,4))==Row{490457});
    times(Row{217346,219285,490457},{});
    relation(544572,{});
    steps=verify();
    cout<<"PASS same bit on the direct interval Z13[2] to X19[4] in "<<steps<<" expansions"<<endl;
}
