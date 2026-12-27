// Check that Y21[10] and Y21[30] cannot support relative Moore lifts.
void check_power21(const Computation& c) {
    auto U=[](int s,Id b){return P.index(198,s,countr_zero(b));};
    auto Y=[](int s,Id b){return P.index(199,s,countr_zero(b));};
    auto X=[](int s,Id b){return P.index(200,s,countr_zero(b));};
    auto ac=[](const vector<int>& S) {
        for (int x:S) for (int y:S) assert(!order.height[x][y]);
    };
    const Row zero{}, one{0};
    auto get=[&](int x,int y){
        if (!order.height[x][y]) return Row{};
        int d=P.degree(x,y);
        assert((d==0 || d==1) && d<=c.stored_width(P.gap(x,y)));
        assert(order.height[x][y]==1);
        const auto& op=c.operation(x,y);
        if (op.empty()) return Row{};
        assert(op.size()==1 && op[0].first==alg.base[d]);
        return c.equations.reduce(op[0].second);
    };
    for (int s=21;s<=25;++s) for(int x:P.group[199][s]) {
        bool hit=s==21 && ((1u<<P.cells[x].i)&30u);
        assert(get(x,U(26,2))==(hit?one:zero));
        if (s>21) assert(!order.height[x][U(26,2)]);
    }
    const vector<int> bottom{U(25,1),U(25,2),U(26,16),U(27,2)};
    const vector<int> top{Y(23,1),Y(25,4),Y(25,8),Y(27,4)};
    // Both projections have the same coordinate at Y24[1].
    int t=Y(24,1);
    for (int s=21;s<24;++s) for (int n:{199,200})
        for (int x:P.group[n][s]) assert(!order.height[x][t]);
    for (int n:{199,200}) for (int x:P.group[n][21]) assert(!order.height[x][Y(22,1)]);
    assert(P.group[199][21].size()==5 && P.group[200][21].size()==6);
    for (bool high:{false,true}) {
        const vector<int>& out=high ? top : bottom;
        ac(out);
        vector<int> in, all;
        for (int n=199;n<=199+high;++n) for (int s=21;s<27;++s)
          for (int x:P.group[n][s]) {
            if(n==199 && s==21 && !(30u&(1u<<P.cells[x].i))) continue;
            all.push_back(x);
            if(any_of(out.begin(),out.end(),[&](int y){return order.height[x][y];}))
                in.push_back(x);
          }
        ac(in);
        for (int x:all) {
            bool y2=x==Y(21,2), y8=x==Y(21,8);
            bool a=x==Y(22,1), b=x==Y(22,2), d=x==Y(22,4);
            bool e=x==X(21,2)||x==X(21,16), f=x==X(21,1)||x==X(21,4);
            bool w=x==X(22,2);
            assert(get(x,out[0])==((high?e:y2||b||d)?one:zero));
            assert(get(x,out[1])==((high?y2||e||f:a)?one:zero));
            assert(get(x,out[2])==((high?w:d)?one:zero));
            Row last=get(x,out[3]);
            if (x==t) assert(last==one);
            else if (high) {
                if (e) assert(last==get(X(21,2),out[3]));
                else if (f) assert(last==get(X(21,1),out[3]));
                else if (!a && !w && !y2) assert(last==(y8?one:zero));
            } else if (!a && !d && !b && !y2 && !y8 && x!=Y(21,4) && x!=Y(21,16))
                assert(last.empty());
        }
        int y=out[3];
        assert(get(t,y)==one);
        Row r=get(Y(21,2),y);
        plus_in(r,get(Y(21,8),y));
        plus_in(r,get(high?X(21,1):Y(22,2),y));
        assert(r==(high?zero:one));
        Row v=get(Y(21,4),y);
        plus_in(v,get(Y(21,16),y));
        assert(v.empty());
    }
    cout << "PASS relative Moore obstruction on Y21 masks 10 and 30" << endl;
}
