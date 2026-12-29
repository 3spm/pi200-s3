// No sixth differential from Z24 can meet X30[4].
// Include after u.hpp in the same signed window.
void checkHopf24(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    List tests{X(27,1),X(27,4),X(27,8),X(27,32),X(28,1),X(28,8),X(28,2),X(30,4)};
    List all;
    append(all,201,24,29);
    direct(all,tests);
    ac(tests);
    assert(P.group[201][24].size()==4 && P.group[201][25].size()==6);
    List pivots{Z(24,4),Z(24,2),Z(25,16),Z(25,2),Z(25,1),Z(25,8),Z(26,1)};
    for(size_t j=0;j<pivots.size();++j) for(size_t i=0;i<=j;++i)
        assert(t.entry(pivots[j],tests[i])==(i==j?one:zero));
    auto killed=[&](const List& V){
        for(int y:tests){
            Row q;
            for(int x:V) plus_in(q,t.entry(x,y));
            assert(q.empty());
        }
    };
    killed({Z(24,1),Z(24,2),Z(24,4),Z(25,1),Z(25,2)});
    killed({Z(24,4),Z(24,8)});
    killed({Z(25,1),Z(25,4)});
    for(int x:all) if(P.cells[x].s>=26 && x!=Z(26,1)) killed({x});
    cout<<"PASS Z24 through X30[4], seven pivots and complete kernel"<<endl;
}
