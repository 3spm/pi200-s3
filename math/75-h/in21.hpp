#include <set>
// Use the completed calculation in the a28T14 placement.
void in21(const Computation& c){
    using namespace sigma;
    using trans13::Poly;
    MatrixTest t{c};
    trans13::Expansion e(c);
    auto X=[](int s,Id m){return cell(200,s,m);};
    auto Z=[](int s,Id m){return cell(201,s,m);};
    List I{Z(12,2)};append(I,201,13,20);
    const int a=X(16,4), b=X(17,2), d=X(17,4);
    List O{a,b,d,X(19,8),X(21,32)};
    direct(I,O);
    const int s=Z(12,2), u=Z(13,1), v=Z(13,2), w=Z(13,8);
    const int k=Z(14,8), l=Z(15,1);
    auto test=[&](const List& xs){
        Row r;
        for(int x:xs)for(int y:{X(19,8),X(21,32)})plus_in(r,t.entry(x,y));
        return c.equations.reduce(r);
    };
    for(int x:I){
        assert(t.entry(x,a)==(x==Z(14,16)?one:zero));
        if(x==Z(14,16))continue;
        if(x!=s)assert(t.entry(x,b)==(x==u||x==k||x==l?one:zero));
        assert(t.entry(x,d)==(x==s||x==w||x==k?one:zero));
        if(x!=s&&x!=u&&x!=v&&x!=w&&x!=k&&x!=l)assert(test({x}).empty());
    }
    // An abbreviation or monomial may be read using its defining
    // polynomial or its pivot. Their difference vanishes identically.
    auto diff=[&](Id i){
        assert(!e.variable(i)&&c.equations.pivots.count(i));
        Poly p;
        if(e.def.at(i)) p=e.row(*e.def.at(i),true);
        else{
            p=Poly{Row{}};
            for(Id j:e.factors.at(i))p=trans13::product(p,e.expand(j,true));
        }
        return trans13::sum(e.expand(i,true),p);
    };
    auto checkrow=[&](const List& xs,const Row& extra,const Row& substitutions){
        Row r=test(xs);
        for(Id i:extra)plus_in(r,c.equations.pivots.at(i));
        Poly p=e.substitute(e.row(r,false));
        for(Id i:substitutions)p=trans13::sum(p,diff(i));
        assert(p.empty());
    };
    checkrow({u,l},{},{518105});
    checkrow({v},{},{275794,646597});
    checkrow({w,k,l},{221189,368487,492642,492643,524378,525107,
           545842,618630,658964,662868,714638,774644,789061,789064,
           804910,804911,804912,822511},{274335,291127,321078,322814});
    cout<<"PASS the incoming test at 21 from all sources at 13 and later"<<endl;
    // For the source at 12 use the additional vanishing bit at 19.
    const int y=X(19,1);
    O.push_back(y);
    direct(I,O);
    for(int x:I)if(x!=s)assert(t.entry(x,y).empty());
    // A term is a product of Boolean variables. A key is active if
    // a pivot or a defining expression is available. Expand the greatest
    // active key and cancel duplicate terms before descending.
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
    times(test({s,k}),{});
    times(t.entry(s,y),{});
    Row f=t.entry(s,b);
    plus_in(f,one);
    for(Id i:f)times(test({l}),{i});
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
    for(Id i:Row{274335,309948,322814,385635,387153,460009,479451,
        503495,530798,531170,544043,544047,544661,559257,565536,571453,
        631537,662636,678648,695857,717385,718012,718014,804898,822605,
        822609,846462,861836,873901})relation(i,{});
    Row mult=t.entry(Z(14,2),X(18,8));
    plus_in(mult,Row{79,2780,2790});
    for(Id i:Row{285216,431936,544266,881559})for(Id j:mult)relation(i,{j});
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
    cout<<"PASS final source at 12, zero image at 21 after "<<steps<<" expansions"<<endl;
}
