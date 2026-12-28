// Retain both units of 68 in the three ordinary tests and the Moore test.
void check_mask68(const Computation& c) {
    auto X=[](int s,Id b){return P.index(200,s,countr_zero(b));};
    auto Y=[](int s,Id b){return P.index(199,s,countr_zero(b));};
    auto Z=[](int s,Id b){return P.index(201,s,countr_zero(b));};
    auto h=[](int x,int y){return order.height[x][y];};
    auto ac=[&](const vector<int>& S){
        for(int x:S) for(int y:S) assert(!h(x,y));
    };
    const Row zero{},one{0};
    auto get=[&](int x,int y){
        if(!h(x,y)) return Row{};
        int d=P.degree(x,y);
        assert(d>=0 && d<=2 && d<=c.stored_width(P.gap(x,y)));
        const auto& op=c.operation(x,y,0);
        if(op.empty()) return Row{};
        assert(op.size()==1 && op.front().first==alg.base[d]);
        return c.equations.reduce(op.front().second);
    };
    const int l=X(14,4), r=X(14,64);
    for(int n:{200,201}) for(int x:P.group[n][15])
        if(h(l,x) || h(r,x)) assert(x==X(15,256) || x==Z(15,16));
    for(int y:{Y(17,8),Y(18,64)}) assert(!h(l,y) && !h(r,y));
    for(int s=15;s<=17;++s) for(int y:P.group[200][s]) {
        assert(h(l,y)<=1 && h(r,y)<=1);
        auto hit=y==X(15,256) || y==X(17,2) || y==X(17,32);
        for(int x:{l,r}) assert(get(x,y)==(hit?one:zero));
    }

    const int A=X(21,16), B=X(21,32), C=X(19,8), D=Y(21,8);
    const vector<int> J{Y(17,2),Y(18,8)}, K{X(17,2),X(17,8),X(17,32)};
    vector<int> mid=J;
    mid.insert(mid.end(),K.begin(),K.end());
    ac(mid);
    for(int z:J) {
        for(int x:{l,r}) assert(h(x,z)==1 && get(x,z)==one);
        for(int y:{A,B,C,D}) assert(h(z,y)==1 && get(z,y)==one);
    }
    for(int z:K) {
        for(int x:{l,r}) assert(h(x,z)==1 && get(x,z)==(z==X(17,8)?zero:one));
        for(int y:{A,B}) assert(h(z,y)==1 && get(z,y)==one);
    }
    const vector<vector<int>> tests{{Y(21,2)},{Y(21,1),Y(20,1)},
                                    {D,Y(20,1)},{A,B,Y(21,16),C}};
    for(const auto& out:tests) {
        const bool moore=out.front()==A;
        ac(out);
        vector<int> S{l,r,X(14,8),X(14,32)};
        for(int s=15;s<=20;s++) for(int n:{200,201}) {
            if(n==201 && !moore) continue;
            for(int x:P.group[n][s]) if(x!=X(15,128)) S.push_back(x);
        }
        vector<int> in, middle;
        if(moore) middle=mid;
        if(out.front()==D) middle=J;
        Row pair68;
        for(int x:S) {
            if(find(middle.begin(),middle.end(),x)!=middle.end()) continue;
            bool used=false;
            for(int y:out) if(h(x,y)) {
                used=true;
                vector<int> expected, found;
                if(x==l || x==r) {
                    if(y==A || y==B) expected=mid;
                    if(y==C || y==D) expected=J;
                    plus_in(pair68,get(x,y));
                } else if((x==X(15,4) || x==Z(15,1)) && (y==A || y==B)) {
                    expected={X(17,2),X(17,8)};
                }
                c.middle(x,y,left_stem,right_stem,[&](int z){found.push_back(z);});
                sort(found.begin(),found.end());
                sort(expected.begin(),expected.end());
                assert(found==expected && h(x,y)==(expected.empty()?1:2));
            }
            if(used) {
                assert(x!=X(15,256) && x!=Z(15,16));
                in.push_back(x);
            }
        }
        ac(in);
        assert(pair68.empty());
    }
    cout<<"PASS the two units of 68 cancel in all four tests"<<endl;
}
