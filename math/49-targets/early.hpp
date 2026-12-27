#include "ranks.hpp"

namespace targets {
// Pair the last obstruction with a functional, adding tests on
// earlier layers where the obstruction is already zero.
void cancel(const Computation& c, const Test& rows) {
    vector<int> out,in;
    int last=13;
    for (auto [s,b] : rows) {
        out.push_back(P.index(199,s,countr_zero(b)));
        last=max(last,s);
    }
    for (int y : out) for (int z : out) assert(!order.height[y][z]);
    for (int s=13; s<last; ++s) for (int x : P.group[200][s]) {
        Row r;
        bool used=false;
        for (int y : out) if (order.height[x][y]) {
            assert(order.height[x][y]==1);
            plus_in(r,c.scalar(x,y));
            used=true;
        }
        assert(r.empty());
        if (used) in.push_back(x);
    }
    for (int x : in) for (int z : in) assert(!order.height[x][z]);
}
void early(const Computation& c) {
    for (auto [s,dim,possible] : vector<array<int,3>>{
            {15,9,0},{16,9,256},{17,4,14},{18,7,120},{19,5,10}}) {
        assert(int(P.group[199][s].size())==dim);
        for (int y : P.group[199][s]) if (!(possible&(1<<P.cells[y].i)))
            for (int j=13; j<s; ++j)
                for (int x : P.group[200][j]) assert(!order.height[x][y]);
    }
    cancel(c,{{17,2},{17,4}});
    cancel(c,{{17,2},{18,8}});
    cancel(c,{{17,8},{18,16},{18,32}});
    assert(ruled_out(c,199,19,2,{{22,2}}));
    cout << "PASS incoming ranks from 13 onward at Y15..19 <= 0,1,2,2,1" << endl;
}
}
