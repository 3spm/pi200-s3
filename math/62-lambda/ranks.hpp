// The same test is made afresh on both sides of each overlap.
Row entry(const Computation& c, int x, int y) {
    assert(order.height[x][y] <= 1);
    return c.scalar(x,y);
}

void clear_page(const Computation& c, int n, int s, int dim) {
    assert(first_grade <= s-2 && s+2 <= last_grade);
    assert(int(P.group[n][s].size()) == dim);
    for (int x : P.group[n][s]) {
        for (int z : P.group[n+1][s-2]) assert(entry(c,z,x).empty());
        for (int z : P.group[n-1][s+2]) assert(entry(c,x,z).empty());
    }
}

#ifdef SMALL_SPHERE
void check(const Computation& c) {
    constexpr int n=SMALL_SPHERE;
    if (n == 3)  {clear_page(c,58,8,1); clear_page(c,57,11,2);}
    if (n == 5)  {clear_page(c,58,7,2); clear_page(c,57,10,2);}
    if (n == 6)  {clear_page(c,56,6,1); clear_page(c,55,9,2); clear_page(c,55,10,2);}
    if (n == 7)  {clear_page(c,57,6,1); clear_page(c,56,9,2);}
    if (n == 8)  {clear_page(c,58,6,1); clear_page(c,57,9,3);}
    if (n == 11) {clear_page(c,56,5,1); clear_page(c,55,8,1);}
    if (n == 18) {clear_page(c,56,4,1); clear_page(c,55,7,3);}
    cout<<"PASS second-page inputs on S^"<<n<<" unchanged on page three"<<endl;
}
#else
Row rank3(const Computation& c, int n, int s, int dim, int target) {
    assert(first_grade <= s-2 && s+3 <= last_grade);
    assert(int(P.group[n-1][s+3].size()) == target);
    clear_page(c,n,s,dim);
    int x0=P.index(n,s,0), y0=P.index(n-1,s+3,0);
    for (int y : P.group[n-1][s+3]) {
        for (int z : P.group[n][s+1]) assert(entry(c,z,y).empty());
        for (int x : P.group[n][s])
            if (x != x0 || y != y0) assert(entry(c,x,y).empty());
    }
    return entry(c,x0,y0);
}

void check(const Computation& c) {
    if constexpr (left_stem == 55) {
        assert(rank3(c,58,8,1,2) == rank3(c,73,11,2,2));
        assert(rank3(c,73,11,2,2) == rank3(c,88,14,2,2));
        cout<<"PASS d3 ranks (58,8) = (73,11) = (88,14)"<<endl;
    } else if constexpr (left_stem == 84) {
        assert(rank3(c,88,14,2,2) == rank3(c,136,22,4,3));
        cout<<"PASS d3 ranks (88,14) = (136,22)"<<endl;
    } else {
        assert(left_stem == 125);
        int x=P.index(200,33,1), y=P.index(199,36,0);
        for (int z : P.group[199][35]) assert(entry(c,x,z).empty());
        for (int z : P.group[200][34]) assert(entry(c,z,y).empty());
        assert(rank3(c,136,22,4,3) == entry(c,x,y));
        cout<<"PASS d3 rank (136,22) = bit 1 on d3 X33[2]"<<endl;
    }
}
#endif
