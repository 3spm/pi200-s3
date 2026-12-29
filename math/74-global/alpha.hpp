// Signed sphere gauge. Detect a product whose vanishing is hidden by monomial linearization.
void checkAlpha(const Computation& c) {
    int x=P.group[196][12].at(4);
    assert(P.cells[x].i==4);
    auto col=[&](int m,int s,int i) {
        int y=P.group[m][s].at(i);
        assert(P.cells[y].i==i);
        assert(order.height[x][y]==1);
        const auto& a=c.operation(x,y);
        assert(a.size()==1 && a.front().first==alg.base[P.degree(x,y)]);
        return c.equations.reduce(a.front().second);
    };
    Row alpha=col(196,14,5);
    assert(alpha==col(195,15,7));
    assert(alpha.size()==1);
    const auto& mon=ring.monomials();
    for(const auto& [k,eq]:c.equations.pivots) {
        if(k>=mon.size() || mon[k].size()!=2)continue;
        if(c.equations.reduce({k})!=alpha)continue;
        for(Id j:mon[k])if(c.equations.reduce({j}).empty()) {
            cout<<"PASS alpha=0, reduced label "<<alpha[0]<<" equals product "<<k
                <<" with vanishing factor "<<j<<" of "<<mon[k][0]<<" "<<mon[k][1]<<endl;
            return;
        }
    }
    assert(false);
}

// The third-boundary calculation is due to filtered_kernel. It uses
// only direct intervals in degrees 0 and 1 and the exact pivot rows.
void checkTen(const Computation& c) {
    auto bit=[](int x){return 1<<P.cells[x].i;};
    auto cell=[&](int m,int s,int i) {
        int y=P.group[m][s].at(i);
        assert(P.cells[y].i==i);return y;
    };
    auto entry=[&](int x,int y) {
        assert(order.height[x][y]<=1);
        Row val;
        if(order.height[x][y]) {
            int d=P.degree(x,y);
            assert(d==0 || d==1);
            for(const auto& [u,f]:c.operation(x,y)) {
                assert(u==alg.base[d]);
                val=c.equations.reduce(f);
            }
        }
        return val;
    };
    const int a=cell(196,12,4), b=cell(197,12,2);
    assert(!order.height[a][b] && !order.height[b][a]);
    Row alpha=entry(a,cell(196,14,5));
    Row delta=entry(a,cell(196,15,2));
    // alpha vanishes by checkAlpha(). Delta is a product
    // with one zero factor. In the saved run that factor is 8252.
    assert(delta.size()==1);
    const auto& mon=ring.monomials();
    assert(mon[delta[0]].size()==2);
    bool zero=false;
    for(Id j:mon[delta[0]]) if(c.equations.reduce({j}).empty()) zero=true;
    assert(zero);
    vector<int> out;
    for(int n:{195,196}) for(int s:{13,14,15}) for(int y:P.group[n][s]) {
        int k=bit(y);
        if(n==196 && s==15 && !(k&5))continue;
        if(order.height[a][y] || order.height[b][y])out.push_back(y);
        Row u,v;
        if(n==196 && s==14 && k==64)u=v=Row{0};
        if(n==196 && s==14 && k==32)u=alpha;
        if(n==195 && s==15 && k==8)u=Row{0};
        if(n==195 && s==15 && k==128)u=alpha;
        if(n==196 && s==15 && k==4){u=delta;v=Row{0};}
        assert(entry(a,y)==u && entry(b,y)==v);
    }
    for(int x:out)for(int y:out)if(x!=y)assert(!order.height[x][y]);
    vector<int> h0;
    for(int x:P.group[196][14]) {
        int v=0;
        for(int y:P.group[196][15]) {
            Row u=entry(x,y);
            if(!u.empty()){assert(u==Row{0});v|=bit(y);}
        }
        h0.push_back(v);
    }
    assert(h0==vector<int>({2,0,16,32,0,8,0,64}));
    cout<<"PASS stable two-cell d3 M197.12[9] = M196.15[10] using alpha=0"<<endl;
}

void check(const Computation& c) {
    checkAlpha(c);
    checkTen(c);
}
