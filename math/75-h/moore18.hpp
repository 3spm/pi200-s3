// Include after compat.hpp. All equalities use the same signed placement.
void moore18(const Computation& c){
    using namespace sigma;
    using trans13::Poly;
    const MatrixTest m{c};
    trans13::Expansion e(c);
    const Poly unit{Row{}};
    const auto add=trans13::sum;
    const auto mul=trans13::product;
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto read=[&](int x,int y){
        assert(h(x,y)<=1);
        return e.row(m.entry(x,y),true);
    };
    const int u=Z(14,1), v=Z(14,2), w=Z(14,4), p=Z(13,2), q=Z(13,4);
    const int f=X(18,8), j=X(19,8);
    for(int x:{u,v,w,p,q}){
        List ordinary;
        append(ordinary,200,P.cells[x].s+1,18);
        ordinary.push_back(j);
        direct({x},ordinary);
        for(int y:ordinary) if(y!=f&&y!=j)assert(read(x,y).empty());
    }
    assert(P.group[201][18].size()==8 && P.group[200][18].size()==5);
    const auto A1=read(u,f), A2=read(v,f), A3=read(w,f);
    const auto B1=read(u,j), B5=read(p,j), B6=read(q,j);
    const auto beta=read(cell(186,12,1),cell(185,16,2));
    assert(add(A3,add(B1,B6))==unit);
    assert(beta==add(unit,add(A2,A3)));
    assert(mul(add(unit,B1),add(B5,beta)).empty());
    assert(read(v,j).empty()&&read(w,j).empty());
    List all;
    append(all,200,15,18);
    append(all,201,15,17);
    for(Id b:{1,2,4,8,16,32,128})all.push_back(Z(18,b));
    direct({u},all);
    const auto r=add(A1,add(A3,B1));
    for(int y:all){
        if(y==Z(18,16))continue;
        Poly want;
        if(y==f||y==Z(18,32))want=A1;
        if(y==Z(18,4)||y==Z(18,8))want=r;
        assert(read(u,y)==want);
    }
    for(int y:all)assert(!h(Z(18,64),y));
    // All changes of lift from 14, plus the two harmless units at 13.
    List extra{Z(13,16),Z(13,32)}, outputs;
    append(extra,201,14,18);
    append(outputs,200,14,18);
    outputs.push_back(j);
    direct(extra,outputs);
    for(int x:extra){
        assert(read(x,X(16,4))==(x==Z(14,16)?unit:Poly{}));
        if(x==Z(14,16))continue;
        assert(read(x,X(17,4))==(x==Z(14,8)?unit:Poly{}));
        if(x==Z(14,8))continue;
        assert(read(x,X(17,2))==(x==Z(15,1)?unit:Poly{}));
        if(x==Z(15,1))continue;
        if(x!=u&&x!=v&&x!=w){
            for(int y:outputs)assert(read(x,y).empty());
        }
    }
    cout<<"PASS all later corrections and the two other units at 13"<<endl;
    cout<<"PASS ordinary columns, Moore obstruction through 18 and three signed relations"<<endl;
}
