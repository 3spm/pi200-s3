// Include after compat.hpp. Use the common signed coordinates throughout.
void pureconnect(const Computation& c) {
    using namespace sigma;
    using trans13::Poly;
    const MatrixTest t{c};
    trans13::Expansion e(c);
    const Poly unit{Row{}};
    const auto add=trans13::sum;
    const auto mul=trans13::product;
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    const int a=X(16,4), b=X(17,2), d=X(17,4), f=X(18,8);
    const int j=X(19,8), k=X(20,4), l=X(21,32);
    List inputs{Z(12,2)}, early, tests;
    assert(P.group[201][12].size()==2);
    append(inputs,201,13,20);
    append(early,200,13,18);
    tests=early;
    for(int y:{j,k,l})tests.push_back(y);
    direct(inputs,tests);
    for(int x:inputs){
        assert(t.entry(x,a)==(x==Z(14,16)?one:zero));
        if(x==Z(14,16))continue;
        for(int y:early){
            if(y==b||y==d||y==f)continue;
            if(y==X(17,8))assert(t.entry(x,y)==t.entry(x,b));
            else if(y==X(17,64))assert(t.entry(x,y)==t.entry(x,d));
            else assert(t.entry(x,y).empty());
        }
    }
    const int u=Z(14,1), v=Z(13,2), w=Z(14,4);
    ac({u,v,w});
    for(int x:{u,v,w})for(int y:{b,d})assert(t.entry(x,y).empty());
    for(int y:{j,k,l})assert(t.entry(w,y).empty());
    for(int x:P.group[200][19])assert(!h(x,k)&&!h(x,l));
    for(int x:P.group[200][20])assert(!h(x,l));
    for(int s:{19,20})for(int x:P.group[201][s])
        for(int y:{j,k,l})assert(!h(x,y));
    cout<<"PASS pure connecting tests, lower obstructions and projection"<<endl;
    auto eval=[&](int x,int y){assert(h(x,y)<=1);return e.row(t.entry(x,y),true);};
    const auto A=eval(u,j), D=eval(v,j);
    const auto B=eval(cell(186,12,1),cell(185,16,2));
    assert(mul(add(A,unit),add(D,B)).empty());
    assert(A==eval(u,k)&&A==eval(u,l));
    assert(D==eval(v,k));
    const Id id=551195;
    assert(e.def.at(id) && c.equations.pivots.count(id));
    assert(*e.def.at(id)==t.entry(v,f));
    assert(add(D,eval(v,l))==add(e.expand(id,true),e.row(*e.def.at(id),true)));
    for(auto [x,y]:vector<pair<int,int>>{
        {Z(16,1),X(19,2)}, {Z(16,16),X(19,4)}, {Z(17,2),X(20,8)}}){
        List out{l};
        if(P.cells[y].s==19)out.push_back(k);
        append(out,200,P.cells[x].s+1,P.cells[y].s);
        direct({x},out);
        for(int z:out)assert(t.entry(x,z)==(z==y?one:zero));
    }
    cout<<"PASS pure connecting columns at X19[8], X20[4], X21[48]"<<endl;
}
