// This checker uses the projection on the sum of three tests at L16.
void gamma185(const Computation& c){
    using namespace sigma;
    using trans13::Poly;
    const MatrixTest m{c};
    trans13::Expansion e(c);
    const Poly onep{Row{}};
    const auto add=trans13::sum;
    auto L=[](int s,Id b){return cell(185,s,b);};
    auto C=[](int s,Id b){return cell(186,s,b);};
    auto z=[&](int x,int y){
        assert(h(x,y)<=1);
        return e.row(m.entry(x,y),true);
    };
    const int u=L(12,2),v=L(12,8);
    List tests;
    append(tests,184,13,16);
    append(tests,186,13,16);
    direct({u,v},tests);
    for(int y:tests){
        if(P.cells[y].n==186 && P.cells[y].s==16)continue;
        if(y!=C(15,16))assert(z(u,y).empty() && z(v,y).empty());
    }
    assert(z(v,C(15,16))==onep);
    assert(P.group[185][11].empty());
    assert(P.group[186][12].size()==4 && P.group[186][16].size()==5);
    List I;
    append(I,185,12,15);
    append(I,186,12,15);
    List O{L(16,1),L(16,2),L(16,4)};
    direct(I,O);
    const auto beta=z(C(12,1),L(16,2));
    for(int x:I){
        Poly g;
        for(int y:O){
            if(h(x,y))for(int a:I)assert(!h(a,x));
            if(P.cells[x].s==15)assert(!h(x,y));
            g=add(g,z(x,y));
        }
        if(x==L(12,1))continue;
        if(x==u)assert(g==z(u,L(16,2)));
        else if(x==C(12,1))assert(g==beta);
        else if(x==C(12,2))assert(g==add(onep,z(cell(201,14,4),cell(200,18,8))));
        else if(x==C(12,8))assert(g==onep);
        else assert(g.empty());
    }
    cout<<"PASS eta lift through 15 and all Moore corrections at L16"<<endl;
}
