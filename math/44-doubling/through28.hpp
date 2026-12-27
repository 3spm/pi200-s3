#include "../49-targets/ranks.hpp"
// A sixth differential out of X22, the last possible target of Z30,
// and a relative incoming image at X30.
void check(const Computation& c) {
    targets::middle(c);
    auto X=[](int s,Id b){return P.index(200,s,countr_zero(b));};
    auto Y=[](int t,Id b){return P.index(199,t,countr_zero(b));};
    auto Z=[](int s,Id b){return P.index(201,s,countr_zero(b));};
    const Row one{0}, zero{};
    assert(P.second.size()==1390 && P.third.size()==869);

    // Choose a lift on X22[8], X23[8]. All intervals to stem 199
    // through 27 are direct or empty and the two columns agree.
    int x=X(22,8), u=X(23,8);
    assert(!order.height[x][u]);
    for (int t=23; t<=27; ++t) for (int y : P.group[199][t]) {
        bool hit=y==Y(26,32) || y==Y(27,16);
        for (int z : {x,u}) {
            assert(order.height[z][y]<=1);
            if (order.height[z][y])
                assert(c.scalar(z,y)==(hit ? one : zero));
            else assert(!hit);
        }
    }

    // Test an arbitrary lift through 27 and its next obstruction,
    // using the same correction at X24[2].
    int v=X(24,2), a=Y(26,16), b=Y(28,16);
    assert(!order.height[x][v] && !order.height[a][b]);
    for (int y : {a,b}) {
        assert(order.height[x][y]<=1 && order.height[v][y]==1);
        assert(c.scalar(x,y)==(y==b ? one : zero));
        assert(c.scalar(v,y)==one);
        for (int s=23; s<P.cells[y].s; ++s)
            for (int z : P.group[200][s])
                if (z!=v) assert(!order.height[z][y]);
    }

    // Three pivots for d2 out of Z30 and lifts of both remaining units.
    assert(P.group[201][30].size()==5);
    const vector<int> cols={Z(30,1),Z(30,2),Z(30,8)};
    const vector<int> pivots={X(32,1),X(32,8),X(32,64)};
    for (int i=0; i<3; ++i)
        for (int j=i; j<3; ++j)
            assert(c.scalar(cols[j],pivots[i])==(i==j ? one : zero));
    for (int z : {Z(30,4),Z(30,16)})
        for (int t=31; t<=34; ++t)
            for (int y : P.group[200][t]) assert(!order.height[z][y]);
    cout << "PASS sixth differential to Y28 and two lifts from Z30" << endl;

    // The first three inputs give the known directions 16, 32, 64.
    // The sum on the last three gives 4 modulo 64. A lift in the
    // relative window suffices, so we need no choice of page here.
    const vector<int> from={Z(27,8),Z(27,4),Z(28,8),
                            Z(23,8),Z(26,2),Z(27,1)};
    for (int i=3; i<6; ++i) for (int j=i+1; j<6; ++j)
        assert(!order.height[from[i]][from[j]]);
    vector<int> to;
    for (int t=24; t<=30; ++t) for (int y : P.group[200][t]) {
        vector<Row> rows(6);
        bool reached=false;
        for (int i=0; i<6; ++i) {
            int z=from[i];
            if (P.cells[z].s>=t || !order.height[z][y]) continue;
            assert(order.height[z][y]==1);
            reached=true;
            rows[i]=c.scalar(z,y);
        }
        if (reached) {
            for (int q : to) assert(!order.height[q][y]);
            to.push_back(y);
        }
        for (int i=0; i<3; ++i)
            assert(rows[i]==(y==X(30,16<<i) ? one : zero));
        if (y==X(30,64)) continue;
        plus_in(rows[3],rows[4]);
        plus_in(rows[3],rows[5]);
        assert(rows[3]==(y==X(30,4) ? one : zero));
    }
    cout << "PASS four incoming directions at X30" << endl;
}
