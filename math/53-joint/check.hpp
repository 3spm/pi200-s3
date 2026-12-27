void check(const Computation& c) {
    const Row zero{}, one{0};
    auto X=[](int s,Id b){return P.index(200,s,countr_zero(b));};
    auto Y=[](int s,Id b){return P.index(199,s,countr_zero(b));};
    auto ac=[](const vector<int>& cells){
        for (int x:cells) for (int y:cells) assert(!order.height[x][y]);
    };
    vector<int> tests{Y(23,1), Y(24,4), Y(24,16), Y(25,2), Y(25,8), Y(26,16), Y(27,1)};
    vector<int> inputs;
    for(int s=19;s<27;++s) for(int x:P.group[200][s]){
        if (s==19 && x!=X(19,1)) continue;
        bool use=false;
        for(int y:tests){
            assert(order.height[x][y]<=1);
            if(order.height[x][y]) use=true;
        }
        if(use) inputs.push_back(x);
    }
    ac(tests);
    ac(inputs);
    auto last_two=[&](int x){
        Row r=c.scalar(x,Y(26,16)); plus_in(r,c.scalar(x,Y(27,1))); return r;
    };
    Row K=last_two(X(19,1)), L=last_two(X(21,2)), H=last_two(X(21,4));
    for(int x:inputs){
        bool b=x==X(19,1), u=x==X(20,1), a=x==X(20,2), h=x==X(20,8);
        bool d=x==X(21,2)||x==X(21,16), v=x==X(21,4), t=x==X(21,32);
        bool w=x==X(22,2);
        assert(c.scalar(x,Y(23,1))==((a||d)?one:zero));
        assert(c.scalar(x,Y(24,4))==((d||w)?one:zero));
        assert(c.scalar(x,Y(24,16))==((u||h||d||v||t)?one:zero));
        assert(c.scalar(x,Y(25,2))==((b||u||a||d)?one:zero));
        assert(c.scalar(x,Y(25,8))==(w?one:zero));
        if(!a && !w)assert(last_two(x)==(b||u?K:d?L:v?H:h||t?one:zero));
    }
    assert(P.group[200][19].size()==5 && P.group[200][21].size()==6);
    for(auto [y,m]:{pair{Y(23,1),18},pair{Y(24,8),23},pair{Y(24,16),54}}) {
        for(int s=21;s<P.cells[y].s;++s) for(int x:P.group[200][s]){
            if(s>21) assert(!order.height[x][y]);
            else {
                assert(order.height[x][y]<=1);
                assert(c.scalar(x,y)==((m>>P.cells[x].i&1)?one:zero));
            }
        }
    }
    cout<<"PASS joint loss in grades 19 and 21"<<endl;
}
