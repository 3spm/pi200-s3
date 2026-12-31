// Test on a prescribed low Moore lift and all free corrections from 16 on.
void check32(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto Q=[](int s,Id b){return cell(197,s,b);};
    auto T=[](int s,Id b){return cell(198,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto sum=[&](List S,List O){
        direct(S,O);
        Row r;
        for(int x:S)for(int y:O)plus_in(r,t.entry(x,y));
        return c.equations.reduce(r);
    };
    List B{X(13,32),X(15,64)}, A=B;
    A.push_back(Z(14,8));A.push_back(Z(15,1));
    List R{Z(13,4),Z(14,1)}, U=A;
    for(int x:R)U.push_back(x);
    ac(U);
    // The one possible successor is retained even as a free correction.
    for(int x:U)for(int n:{200,201})for(int s=13;s<=15;++s)
        for(int y:P.group[n][s])if(h(x,y))assert(y==Z(14,64));
    U.push_back(Z(14,64));
    for(int n:{200,201})append(U,n,16,20);
    List O;
    append(O,199,14,18);
    direct(B,O);
    for(int y:O)assert(sum(B,{y})==zero);
    O.clear();append(O,200,14,18);
    direct(U,O);
    for(int y:O){
        assert(sum(A,{y})==zero);
        for(int x:U)if(find(A.begin(),A.end(),x)==A.end()){
            if(y==X(18,8)&&(x==R[0]||x==R[1]))continue;
            assert(t.entry(x,y)==zero);
        }
    }
    // Each of the three ordinary columns goes through 17. A nonzero
    // leading obstruction at 18 would force i18=1.
    for(int x:{R[0],R[1],Z(14,4)}){
        direct({x},O);
        for(int y:O)if(y!=X(18,8))assert(t.entry(x,y)==zero);
    }
    Row relation=sum(R,{X(19,8)});
    plus_in(relation,sum({Z(14,4)},{X(18,8)}));
    assert(c.equations.reduce(relation)==one);
    cout<<"PASS low lift and the three incoming tests at 18 and 19"<<endl;
    O={X(21,32),X(19,8),Y(21,16),Y(19,8)};
    ac(O);direct(U,O);
    for(int x:U)if(find(A.begin(),A.end(),x)==A.end())
        assert(sum({x},O)==zero);
    Row r=sum(A,O);
    plus_in(r,sum({T(12,1),T(14,16)},{Q(18,16),Q(20,2)}));
    plus_in(r,sum({T(12,1),T(14,16),Y(12,1)},{T(17,4),T(18,2)}));
    assert(c.equations.reduce(r).empty());
    cout<<"PASS the four tests on X13[32] sum to the difference of the two formulas for q"<<endl;
    for(auto [x,z]:vector<pair<int,int>>{{Z(16,1),X(19,2)},
                                         {Z(16,16),X(19,4)},{Z(17,2),X(20,8)}}){
        List tests;append(tests,200,P.cells[x].s+1,P.cells[z].s);
        direct({x},tests);
        for(int y:tests)assert(t.entry(x,y)==(y==z?one:zero));
    }
    cout<<"PASS the three independent top corrections through 20"<<endl;
}
