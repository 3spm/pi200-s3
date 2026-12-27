// Scalar tests on the downward closure of an antichain of outputs.
// After choosing one leading mask, enumerate *all* compatible binary
// coordinates on the intervening input cells. Test these simultaneously.
#pragma once
namespace targets {
using Test = vector<pair<int,Id>>;

bool ruled_out(const Computation& c, int n, int s, Id mask, const Test& test) {
    vector<int> out, first, later;
    int last=s;
    for (auto [grade,bit] : test) {
        assert(has_single_bit(bit) && grade>=s+2 && grade-s<=max_gap);
        out.push_back(P.index(n-1,grade,countr_zero(bit)));
        last=max(last,grade);
    }
    for (int a : out) for (int b : out) assert(!order.height[a][b]);
    vector<int> inputs;
    for (int k=s; k<last; ++k) for (int x : P.group[n][k]) {
        if (k==s && !(mask & (1u<<P.cells[x].i))) continue;
        bool used=false;
        for (int y : out) if (k<P.cells[y].s && order.height[x][y]) {
            assert(order.height[x][y]==1);
            used=true;
        }
        if (used) {
            (k==s ? first : later).push_back(x);
            inputs.push_back(x);
        }
    }
    for (int a : inputs) for (int b : inputs) assert(!order.height[a][b]);
    assert(later.size()<=16 && out.size()<=12);
    for (Id correction=0; correction<(1u<<later.size()); ++correction) {
        vector<int> chosen=first;
        bits(correction,[&](int i) { chosen.push_back(later[i]); });
        Rows values;
        for (int y : out) {
            Row r;
            for (int x : chosen) if (order.height[x][y]) plus_in(r,c.scalar(x,y));
            values.push_back(r);
        }
        bool contradiction=false;
        for (Id m=1; m<(1u<<out.size()) && !contradiction; ++m) {
            Row r;
            bits(m,[&](int i) { plus_in(r,values[i]); });
            contradiction=(r==Row{0});
        }
        if (!contradiction) return false;
    }
    return true;
}

// The coordinate plane supported by 'units' meets the raw final cycles
// only at zero. Each nonzero vector may use a different test.
void bound(const Computation& c, int n, int s, int dim, Id units,
           int remaining, const vector<Test>& tests) {
    assert(int(P.group[n][s].size())==dim);
    assert(units<(1u<<dim) && dim-popcount(units)==remaining);
    for (Id x=units; x; x=(x-1)&units) {
        bool excluded=false;
        for (const Test& test : tests) if (ruled_out(c,n,s,x,test)) {
            excluded=true;
            break;
        }
        if (!excluded) cerr << "unresolved " << n << " " << s << " " << x << endl;
        assert(excluded);
    }
    cout << "PASS raw cycles in U(" << n << "," << s << ") <= " << remaining << endl;
}

void middle(const Computation& c) {
    bound(c,199,20,3,2,2,{{{22,4}}});
    bound(c,199,21,5,3,3,{{{25,1},{25,2},{25,4},{25,16},{26,16}}});
    bound(c,199,22,5,23,1,{{{25,2},{25,4},{25,16}},
                            {{26,4},{27,2},{28,32},{29,4}}});
    bound(c,199,23,1,0,1,{});
    bound(c,199,24,5,3,3,{{{26,8},{27,2}}});
    bound(c,199,25,4,4,3,{{{28,16}}});
    bound(c,199,26,6,11,3,{{{28,32},{29,2}},{{30,2}}});
    bound(c,199,27,5,8,4,{{{31,1}}});
    assert(P.group[199][28].size()==5);
    assert(ruled_out(c,199,28,6,{{33,1}}));
    cout << "PASS raw cycles in U(199,28) <= 4" << endl;
    bound(c,199,29,4,3,2,{{{31,32},{32,1}}});
    bound(c,199,30,5,13,2,{{{32,4},{32,8},{33,2}}});
    bound(c,199,31,7,21,4,{{{33,64},{34,2},{34,32}}});
}
void high(const Computation& c) {
    bound(c,199,32,4,2,3,{{{34,8}}});
    bound(c,199,33,6,53,2,{{{35,1},{35,4},{36,2}},{{37,32}}});
    bound(c,199,34,7,18,5,{{{36,16}},{{38,128}}});
    bound(c,199,35,5,9,3,{{{37,16},{38,64}}});
    bound(c,199,36,8,27,4,{{{38,1},{38,16},{38,32}},{{39,1}}});
    bound(c,199,37,8,107,3,{{{39,4},{39,16},{39,64}},{{40,4},{40,32}},
                            {{40,2},{41,64}}});
}
}
