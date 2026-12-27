#include "../47-nu22/target.hpp"
#include "../44-doubling/late.hpp"

// Masks denote single coordinates, in the basis of the primary resolution.
void check(const Computation& c) {
    auto X=[](int s,Id b){return P.index(200,s,countr_zero(b));};
    auto Y=[](int t,Id b){return P.index(199,t,countr_zero(b));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    const Row one{0}, zero{};
    assert(P.group[200][20].size()==4 && P.group[200][21].size()==6 &&
           P.group[200][22].size()==4);
    for (int s : {20,21,22}) {
        int x=X(s,s==20 ? 4 : 8);
        // The raw input lifts through grade 25 by the diagram of ideals.
        for (int t=s+1; t<=25; ++t)
            for (int y : P.group[199][t]) assert(!order.height[x][y]);

        vector<int> S{x}, T;
        for (int j=s+1; j<=22; ++j)
            for (int z : P.group[200][j]) S.push_back(z);
        if (s==20) T={Y(23,1),Y(24,4),Y(24,8),Y(27,4)};
        if (s==21) T={Y(24,4),Y(25,1),Y(27,2)};
        if (s==22) T={Y(27,4)};
        for (auto& layer : {S,T})
            for (int u : layer) for (int v : layer)
                assert(!order.height[u][v]);
        for (int y : T) {
            for (int j=23; j<P.cells[y].s; ++j)
                for (int z : P.group[200][j]) assert(!order.height[z][y]);
            for (int z : S) assert(order.height[z][y]<=1);
        }
    }

    Row r=c.scalar(X(22,8),Y(27,4));
    Row A=c.scalar(X(21,1),Y(27,4));
    Row B=c.scalar(X(21,2),Y(27,4));
    Row C=c.scalar(X(22,2),Y(27,4));
    Row q=c.scalar(X(22,2),Y(27,2));
    for (int s=20; s<=22; ++s) for (int z : P.group[200][s]) {
        Id b=bit(z);
        if (s==20 && b!=4) continue;
        bool u=s==21, v=s==22;
        bool e=u && (b&18), f=u && (b&5), w=v && b==2;
        assert(c.scalar(z,Y(23,1))==(e ? one : zero));
        assert(c.scalar(z,Y(24,4))==((e||w) ? one : zero));
        assert(c.scalar(z,Y(24,8))==((e||f) ? one : zero));
        Row expected=s==20 ? one : f ? A : e ? B : w ? C : zero;
        if ((u && (b&48)) || (v && b==8)) plus_in(expected,r);
        assert(c.scalar(z,Y(27,4))==expected);
        if ((u && b==8) || v) {
            assert(c.scalar(z,Y(25,1))==((v && (b&3)) ? one : zero));
            assert(c.scalar(z,Y(27,2))==(w ? q : (u || b==1) ? one : zero));
        }
    }
#ifdef PI200_CHART_INPUT
    assert(P.second.size()==932 && P.third.size()==729);
    assert(r.empty());
    check_nu22_target(c);
    cout << "PASS r=0, X20[4] and X21[8] lift through 25 but fail by 27" << endl;
#else
    cout << "PASS X21[8] and one of X20[4], X22[8] lift through 25 but fail by 27" << endl;
#endif
    check_late(c);
}
