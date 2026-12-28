// All coordinates in this file are individual bits, except for group masks.
void check(const Computation& c) {
    const Row one{0}, zero{};
    const auto cell = [](int n, int s, Id b) { return P.index(n,s,countr_zero(b)); };
    const auto bit = [](int x) { return 1u << P.cells[x].i; };
    const auto ac = [](const vector<int>& S) {
        for (int x : S) for (int y : S) assert(!order.height[x][y]);
    };
    const auto direct = [&](int x,int y) {
        assert(P.gap(x,y)>0 && P.gap(x,y)<=max_gap);
        assert(order.height[x][y]<=1 && P.degree(x,y)==0);
        return order.height[x][y] ? c.scalar(x,y) : zero;
    };
    const auto column = [&](int n,int s,Id b,int t,Id value,Id free=0) {
        int x=cell(n,s,b);
        for(int y:P.group[n-1][t]) if(!(free&bit(y)))
            assert(direct(x,y)==((value&bit(y)) ? one : zero));
    };
    // A lift on X23[12] through 29. Omit Y29[8] until the last step.
    vector<int> S{cell(200,23,4), cell(200,23,8), cell(200,24,8),
                  cell(200,24,16), cell(200,25,2)}, T;
    ac(S);
    for(int t=24;t<=29;++t) for(int y:P.group[199][t]) {
        if(t==29 && bit(y)==8) continue;
        bool used=false;
        Row sum;
        for(int x:S) if(P.cells[x].s<t) {
            plus_in(sum,direct(x,y));
            if(order.height[x][y]) used=true;
        }
        if (used) T.push_back(y);
        assert(sum.empty());
    }
    ac(T);
    column(200,27,16,29,8);
    cout<<"PASS X23[12] lifts through 29"<<endl;

    // W21[4] has connecting representative with leading symbol Z25[32].
    for(int t=22;t<=25;++t) column(202,21,4,t,t==25 ? 32 : 0);
    cout<<"PASS W21[4] gives Z25[32]"<<endl;

    // Raw third kernel at 23, dimensions at 24 and a third boundary.
    assert(P.group[201][21].size()==2 && P.group[201][22].size()==5);
    for(int x:P.group[201][21]) {
        column(201,21,bit(x),23,0);
        column(201,21,bit(x),24,bit(x)==1?4:0,57);
    }
    for(int x:P.group[201][22])
        column(201,22,bit(x),24,bit(x)==1?57:0);
    for(int x:P.group[202][22])
        column(202,22,bit(x),24,0);
    assert(P.group[201][23].size()==6 && P.group[201][24].size()==4);
    for(int x:P.group[201][23]) {
        Id b=bit(x);
        column(201,23,b,25,0);
        column(201,23,b,26,b==1?1:b==4?4:b==16?8:0);
    }
    for(int x:P.group[201][24]) {
        Id b=bit(x);
        column(201,24,b,26,0);
        column(201,24,b,27,b==8?1:b<4?4:0,b==8?40:41);
    }
    column(202,21,2,23,0);
    column(202,21,2,24,4,8);
    cout<<"PASS raw third kernel at 23 and one remaining line at 24"<<endl;

    // Third-kernel bounds. In each line use only the second-kernel
    // units. For third columns ignore the incoming second image.
    for(int s=25;s<=28;++s)
        assert((P.group[201][s].size()==array<int,4>{6,2,4,4}[s-25]));
    for(int s=25;s<=28;++s) for(int x:P.group[201][s]) {
        Id b=bit(x), m=0;
        if(s==25) m=b==2?32:b==16?40:0;
        if(s==26) m=b==1?2:0;
        if(s==27) m=b==1?8:0;
        if(s==28) m=b==8?64:0;
        column(201,s,b,s+2,m);
        if(!m && s==25) column(201,s,b,28,b==8?8:b==32?0:1,2);
        if(!m && s==26) column(201,s,b,29,16,8);
        if(!m && s==27) column(201,s,b,30,b==2?0:b==4?32:16,64);
    }
    cout<<"PASS third kernels at 25,26,27 lie in <5,32>, 0, <2>"<<endl;

    // The remaining units at 27 and 28 have no obstruction through 31.
    // The terminal obstruction at 32 is in the known earlier image.
    for(auto [s,b]:vector<pair<int,Id>>{{27,2},{28,1},{28,2},{28,4}}) {
        for (int t=s+1;t<32;++t) column(201,s,b,t,0);
        column(201,s,b,32,0,8+64+256);
    }
    cout<<"PASS no new incoming rank to X32 from grades 27..28"<<endl;

    // The residual unit at 23 is an eta product from X22[8].
    auto Y=[&](int s,Id b){return cell(199,s,b);};
    auto X=[&](int s,Id b){return cell(200,s,b);};
    auto Z=[&](int s,Id b){return cell(201,s,b);};
    auto eta=[&](int x,int y){
        assert(P.degree(x,y)==2 && order.height[x][y]<=1);
        Row result;
        if(order.height[x][y])
            for(const auto& [k,u]:c.operation(x,y))
                if(k==alg.base[2]) plus_in(result,c.equations.reduce(u));
        return result;
    };
    for(int y:P.group[201][23])
        assert(eta(X(22,8),y)==(bit(y)==32 ? one : zero));
    for(int t=25;t<=28;++t)
        column(200,24,16,t,t==28 ? 8 : 0);
    for(int t=26;t<=28;++t)
        column(200,25,2,t,t==28 ? 1 : 0);
    // Common projection of obstructions out of X22, including the
    // coordinate on Y29[4] of the connecting representative.
    T={Y(26,4),Y(26,32),Y(27,1),Y(27,16),Y(28,2),Y(28,4),Y(29,4)};
    ac(T);
    S.clear();
    for(int s=22;s<=28;++s) for(int x:P.group[200][s]) {
        if(s==22 && bit(x)!=8)continue;
        if(none_of(T.begin(),T.end(),[&](int y){return order.height[x][y];}))continue;
        S.push_back(x);
        auto a=[&](int i){
            return order.height[x][T[i]] ? direct(x,T[i]) : zero;
        };
        assert(a(0)==(x==X(23,1)?one:zero));
        assert(a(2)==(x==X(24,2)?one:zero));
        if(x==X(23,1) || x==X(24,2))continue;
        assert(a(4)==a(3));
        assert(a(3)==zero || a(3)==one);
        assert(a(5)==(a(3)==one ? direct(X(22,8),T[5]) : zero));
        bool first=x==X(22,8),next=x==X(23,4)||x==X(23,8);
        assert(a(1)==(first||next ? one : zero));
        if(!first)assert(a(6)==(next?direct(X(23,8),T[6]):zero));
    }
    ac(S);
    for(int x:P.group[199][28])assert(!order.height[x][Y(29,4)]);
    cout<<"PASS normalized obstruction of X22[8] at 28 and 29"<<endl;

    // Remove the Y29[4] component. The remaining product has just
    // X30[32] through 31 and its closure misses the terminal tests.
    S={Y(28,16),Y(29,1),Y(29,2),Y(29,8)};
    assert(P.group[199][28].size()==5 && P.group[199][29].size()==4);
    for(int s=30;s<=32;++s)for(int x:P.group[199][s]) S.push_back(x);
    for(int x:S)for(int t=P.cells[x].s+1;t<=32;++t)for(int y:P.group[200][t]){
        if(x==Y(28,16) && y==X(30,32))assert(eta(x,y)==one);
        else if(t<32 || (bit(y)&5))assert(!order.height[x][y]);
    }
    // The three comparison lifts and the two connecting images.
    for(int x:{X(30,32),X(31,2),X(31,4)})
        for(int n:{199,200})for(int s=P.cells[x].s+1;s<=32;++s)
            for(int y:P.group[n][s])assert(!order.height[x][y]);
    for(int t=28;t<=30;++t)column(201,27,4,t,t==30?32:0);
    column(201,27,4,31,0,6);
    assert(direct(Z(27,4),X(31,2))==direct(Z(27,4),X(31,4)));
    column(201,29,1,30,0);
    column(201,29,1,31,6);
    for(int x:{Z(27,4),Z(29,1)})for(int y:P.group[200][32]){
        Row v=direct(x,y);
        if(bit(y)==1)assert(v.empty());
    }
    cout<<"PASS d9 test via the eta product from X22[8]"<<endl;
}
