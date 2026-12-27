// The two additional top symbols in the ambiguity of a nu comparison.
void check_nu14(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto bit=[](int i){return 1u<<P.cells[i].i;};
    auto square=[](int i,int d) {
        Id a=0;
        for (auto [j,v] : P.cells[i].out)
            if (P.degree(i,j)==d && (v&1)) a^=1u<<P.cells[j].i;
        return a;
    };
    const Row zero{}, one{0};
    int x=cell(189,13,1), y=cell(189,13,4), u=cell(189,14,2), v=cell(189,16,32);
    assert(square(x,16)==24 && square(y,16)==8);
    const vector<int> S{x,y,u,v};
    for (int i : S) for (int j : S) assert(!order.height[i][j]);

    // In the upward closure through grade 16, the only other cells
    // contributing to pi_189 are paid for by second differentials.
    int a=cell(189,15,64), b=cell(189,16,8);
    int l=cell(190,13,1), m=cell(190,14,2);
    for (int i : {x,y,u,v,l,m}) {
        for (int s=P.cells[i].s+1; s<=16; ++s)
            for (int j : P.group[189][s])
                if (order.height[i][j]) assert(j==a || j==b);
    }
    assert(c.scalar(l,a)==one && c.scalar(m,b)==one);

    // The middle correction u has coefficient p on each of three
    // outputs. Its actual value is one by the degree-73 argument.
    Row p={ring.variable(30,1011),ring.variable(30,1012)};
    normalize(p);
    p=c.equations.reduce(p);
    Row q=c.scalar(x,cell(188,17,16));
    vector<int> T;
    for (int s=14; s<=19; ++s) for (int j : P.group[188][s]) {
        bool active=false;
        for (int i : S) if (P.cells[i].s<s) {
            assert(order.height[i][j]<=1);
            active |= order.height[i][j]!=0;
        }
        if (!active) continue;
        for (int k : T) assert(!order.height[k][j]);
        T.push_back(j);
        assert(s>=17);
        if (s==19) {
            assert(bit(j)!=16);
        } else if (s==18 && bit(j)==8) {
            assert(c.scalar(v,j)==one);
        } else {
            assert(bit(j)==16 || (s==17 && bit(j)==128));
            assert(c.scalar(x,j)==q && c.scalar(y,j)==p && c.scalar(u,j)==p);
            assert(!order.height[v][j]);
        }
    }
    assert(c.scalar(v,cell(188,18,8))==one);

    // The obstruction b at grade 19 must be a raw third cycle.
    assert(P.group[188][19].size()==7);
    for (int i : P.group[188][19]) {
        for (int j : P.group[187][21]) {
            bool nonzero=((bit(i)&17) && bit(j)==8) || (bit(i)==8 && bit(j)==16);
            assert(c.scalar(i,j)==(nonzero ? one : zero));
        }
        assert(!square(i,1));
        assert(square(i,16)==(bit(i)==2 ? 8u : bit(i)==32 ? 4u : 0u));
    }
    for (int i : P.group[188][20])
        for (int j : P.group[187][22]) assert(c.scalar(i,j)==zero);
    Id checked=0;
    for (auto& col : P.third) {
        if (col.n!=188 || col.s!=19 || !(col.x&102)) continue;
        assert(has_single_bit(col.x) && col.boundaries.empty());
        bool seen=false;
        for (auto [key,mask] : col.values) if (mask&4) {
            assert(key==0);
            seen=!seen;
        }
        assert(seen==(col.x==32));
        checked|=col.x;
    }
    assert(checked==102);
    // The residual H16 image 8 vanishes in the relative interval.
    int d=cell(204,17,2);
    for (int s=18; s<=20; ++s) for (int j : P.group[203][s]) {
        if (s<20) assert(!order.height[d][j]);
        else {
            assert(order.height[d][j]<=1);
            assert(c.scalar(d,j)==(bit(j)==8 ? one : zero));
        }
    }
    cout << "PASS Moore comparisons on 1 and 4 in U(189,13), giving D14[24,8]" << endl;
}
