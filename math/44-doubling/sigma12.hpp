// The earlier Moore comparison lifting a prescribed nu product from Z12.
void check_sigma12(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto U=[&](int s,Id b){return cell(189,s,b);};
    auto V=[&](int s,Id b){return cell(188,s,b);};
    auto square=[](int i,int d){
        Id a=0;
        for (auto [j,v] : P.cells[i].out)
            if (P.degree(i,j)==d && (v&1)) a^=1u<<P.cells[j].i;
        return a;
    };
    int x=U(12,2), u=U(14,2), w=U(15,4), v=U(16,32);
    const vector<int> S{x,u,w,v};
    const Row zero{}, one{0};
    for (int i : S) {
        for (int j : S) assert(!order.height[i][j]);
        for (int s=P.cells[i].s+1; s<=16; ++s)
            for (int j : P.group[189][s]) if (order.height[i][j])
                assert(j==U(15,64) || j==U(16,8));
        assert(!order.height[i][V(19,16)]);
    }

    Row p={ring.variable(30,1011),ring.variable(30,1012)};
    normalize(p);
    p=c.equations.reduce(p);
    Row a=c.scalar(x,V(17,4)), b=c.scalar(x,V(18,16));
    vector<int> T;
    for (int s=13; s<=18; ++s) for (int y : P.group[188][s]) {
        for (int i : S) assert(order.height[i][y]<=1);
        bool reached=false;
        for (int i : S) reached |= order.height[i][y]!=0;
        if (reached) {
            for (int j : T) assert(!order.height[j][y]);
            T.push_back(y);
        }
        if (y==V(18,8)) {
            assert(c.scalar(v,y)==one);
            continue;
        }
        Id bit=1u<<P.cells[y].i;
        bool A=(s==17 && (220&bit)) || y==V(18,1);
        bool B=(s==17 && (144&bit)) || y==V(18,16);
        Row expected=A ? a : zero;
        if (B) plus_in(expected,b);
        assert(c.scalar(x,y)==expected);
        assert(c.scalar(u,y)==(B ? p : zero));
        assert(c.scalar(w,y)==(A ? one : zero));
        assert(c.scalar(v,y)==zero);
    }

    // The primary comparisons on [11,14]. A trailing pure top change
    // is immaterial because the two consecutive sigma columns compose to zero.
    assert(P.group[205][11].empty());
    int h=cell(186,11,1);
    assert(square(h,4)==2 && square(h,16)==2 && square(x,16)==2);
    assert(P.group[190][12].size()==3);
    for (int i : P.group[190][12]) {
        for (int j : P.group[189][14]) assert(c.scalar(i,j)==zero);
        assert(square(i,8)==(i==cell(190,12,4) ? 2u : 0u));
    }
    assert(square(cell(197,13,2),8)==0);
    for (int i : P.group[189][13]) assert(!(square(i,16)&~56u));
    cout << "PASS earlier comparison on the Moore lift from grade 12" << endl;
}
