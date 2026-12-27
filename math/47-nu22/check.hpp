// Extend the grade-14, grade-15 and grade-17 lifts through grade 22.
void check_nu22(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto L=[&](int s,Id b){return cell(189,s,b);};
    auto N=[&](int s,Id b){return cell(188,s,b);};
    auto D=[&](int s,Id b){return cell(204,s,b);};
    auto V=[&](int s,Id b){return cell(203,s,b);};
    auto bit=[](int i){return 1u<<P.cells[i].i;};
    auto square=[&](int i,int d){
        Id a=0;
        for (auto [j,v] : P.cells[i].out)
            if (P.degree(i,j)==d && (v&1)) a^=bit(j);
        return a;
    };
    const Row zero{}, one{0};
    // Restrict to the upward closure of S, deleting three maximal cells
    // at N20. Check the whole remaining target antichain at once.
    int x=L(13,2), y=L(13,4), u=L(14,2), w=L(15,8), v=L(16,32);
    int r=L(16,4), t=L(16,128), a=L(16,1), b=L(17,1), h=L(16,512);
    vector<int> S{x,y,u,w,v,r,t,L(14,8),L(14,16),L(14,32)}, T;
    for (int i:S) {
        for (int j:S) assert(!order.height[i][j]);
        for (int s=P.cells[i].s+1; s<=16; ++s)
            for (int j:P.group[189][s]) if (order.height[i][j])
                assert((i==u && j==L(15,64)) ||
                       ((i==x || i==y) && j==L(16,8)));
    }
    for (int s=14; s<=20; ++s) for (int j:P.group[188][s]) {
        if (s==20 && (bit(j)&28)) continue;
        bool used=false;
        for (int i:S) {
            if (P.cells[i].s>=s) continue;
            assert(order.height[i][j]<=1);
            used |= order.height[i][j]!=0;
        }
        if (!used) continue;
        assert(s>=17);
        for (int k:T) assert(!order.height[k][j]);
        T.push_back(j);
        bool A=j==N(18,8), B=j==N(20,1), C=j==N(19,4), E=j==N(19,64);
        if (!(C||E)) for (Id m:{8u,16u,32u}) assert(c.scalar(L(14,m),j)==zero);
        if (!(A||B||C||E)) {
            assert(c.scalar(x,j)==zero);
            assert(c.scalar(y,j)==c.scalar(u,j));
        }
        if (!(B||C||E)) assert(c.scalar(v,j)==(A ? one : zero));
        if (!(C||E)) assert(c.scalar(w,j)==(B ? one : zero));
        assert(c.scalar(r,j)==(C ? one : zero));
        assert(c.scalar(t,j)==(C||E ? one : zero));
    }
    for (int j:{N(18,8),N(20,1),N(19,4),N(19,64)})
        assert(find(T.begin(),T.end(),j)!=T.end());

    // Kill masks 4 and 16 in grade 20. The input 516 lifts through
    // the same cutoff after changing its coefficient at L17[1].
    vector<int> U{a,b,r,h}, W;
    for (int i:U) for (int j:U) assert(!order.height[i][j]);
    for (int s=17; s<=20; ++s) for (int j:P.group[188][s]) {
        bool used=false;
        for (int i:U) if (P.cells[i].s<s) {
            assert(order.height[i][j]<=1);
            used |= order.height[i][j]!=0;
        }
        if (!used) continue;
        assert(s>=19);
        for (int k:W) assert(!order.height[k][j]);
        W.push_back(j);
        assert(c.scalar(b,j)==(j==N(20,16) ? one : zero));
        if (j!=N(20,16)) {
            assert(c.scalar(a,j)==(j==N(20,4) ? one : zero));
            assert(c.scalar(r,j)==c.scalar(h,j));
        }
    }
    for (int j:{N(20,4),N(20,16)}) assert(find(W.begin(),W.end(),j)!=W.end());
    assert(square(r,1)==square(h,1) && (square(r,16)^square(h,16))==11);
    assert(square(x,16)==32 && square(y,16)==8);

    assert(square(L(14,8),16)==4 && square(L(14,16),16)==24);
    assert(square(L(14,32),16)==16);

    // Pinch correction at [17,22], also valid in [18,22].
    int z=cell(197,16,2);
    assert(!square(z,8));
    for (int s=17; s<=19; ++s) for (int j:P.group[196][s]) {
        if (s<19) assert(!order.height[z][j]);
        else {
            assert(order.height[z][j]<=1);
            assert(c.scalar(z,j)==(bit(j)==2 ? one : zero));
        }
    }
    for (int i:P.group[188][21]) {
        assert(!square(i,1));
        if (bit(i)!=1) assert(!(square(i,16)&~16u));
    }
    for (int j:P.group[203][22])
        assert(c.scalar(D(20,1),j)==(bit(j)==16 ? one : zero));

    cout << "PASS Moore comparison inputs for D14, D15 and D17" << endl;
}
