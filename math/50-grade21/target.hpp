// A test for the nu product of the obstruction at N20.
void check(const Computation& c) {
    auto A=[](int s,Id b){return P.index(192,s,countr_zero(b));};
    auto B=[](int s,Id b){return P.index(191,s,countr_zero(b));};
    int a=B(17,16), b=B(18,2), d=B(18,4), y=B(21,1);
    const vector<int> T{a,b,d,y};
    vector<int> S;
    for (int i:T) for (int j:T) assert(!order.height[i][j]);
    for (int s=14;s<=20;++s) for (int x:P.group[192][s]) {
        bool used=false;
        for (int j:T) if (s<P.cells[j].s && order.height[x][j]) {
            assert(order.height[x][j]==1);
            used=true;
        }
        if (used) S.push_back(x);
    }
    const Row zero{}, one{0};
    for (int x:S) {
        for (int i:S) assert(!order.height[x][i]);
        assert(P.cells[x].s<=15);
        bool pair=(x==A(15,1) || x==A(15,8));
        assert(c.scalar(x,a)==(pair ? one : zero));
        Row r=c.scalar(x,b);
        plus_in(r,c.scalar(x,d));
        assert(r==((pair || x==A(15,4)) ? one : zero));
        if (pair) assert(c.scalar(x,y)==c.scalar(A(15,1),y));
        else if (x!=A(15,4)) assert(c.scalar(x,y)==zero);
    }
    cout << "PASS projection on bit 1 at U(191,21) from grade 14" << endl;
}
