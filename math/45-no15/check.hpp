#include "../50-grade21/earlier.hpp"
#include "../49-targets/early.hpp"
#include "../48-grade18/check.hpp"
#include "../47-nu22/check.hpp"
#include "../44-doubling/sigma12.hpp"
#include "../44-doubling/sigma20.hpp"
#include "../46-nu/compare.hpp"
#include "../44-doubling/nu20.hpp"

// The linear functional cutting down the actual symbols at X13.
void check(const Computation& c) {
    targets::early(c);
    check_nu20(c);
    check_sigma20(c);
    check_nu14(c);
    check_sigma12(c);
    check_nu22(c);
    check_earlier(c);
    check_grade18();
    assert(P.second.size()==962 && P.third.size()==725);
    assert(P.group[200][13].size()==6);
    const int y=P.index(199,18,4);
    for (int s=14; s<18; ++s)
        for (int z : P.group[200][s]) assert(!order.height[z][y]);

    // Identify the two affine coordinates at U(185,12) by their chart
    // columns, including the absence of earlier boundary variables.
    int found=0;
    for (auto& col : P.third) {
        if (col.n!=185 || col.s!=12 || (col.x!=1 && col.x!=2)) continue;
        assert(col.boundaries.empty() && col.values.size()==1);
        assert(col.values[0].first==(col.x==1 ? 1155u : 1158u));
        assert(col.values[0].second==8);
        found |= col.x;
    }
    assert(found==3);
    const Row zero{}, one{0};
    const Row p=c.equations.reduce({ring.variable(30,1158)});
    assert(c.equations.reduce({ring.variable(30,1155)})==one);
    for (int x : P.group[200][13]) {
        int i=P.cells[x].i;
        assert(order.height[x][y]<=1);
        assert(c.scalar(x,y)==(i==1 ? p : i==3 ? one : zero));
    }
    cout << "PASS Y18[16] reads p1158 [2] + [8] with no later changes" << endl;

    // No relative boundary with source at or above 12 can have this
    // coordinate. The lone source at 11 is not a second cycle.
    int first=P.index(199,17,0);
    for (int s=12; s<17; ++s)
        for (int x : P.group[200][s]) assert(!order.height[x][first]);
    assert(P.group[200][11].size()==1);
    bool fails=false;
    for (int y : P.group[199][13])
        if (c.scalar(P.index(200,11,0),y)==one) fails=true;
    assert(fails);

    // Both tests vanish on the third images from the coextension
    // subspace in W15, including all second indeterminacies.
    Id checked=0;
    for (auto& col : P.third) {
        if (col.n!=202 || col.s!=15 || !(col.x&62)) continue;
        assert((col.x&62)==col.x && has_single_bit(col.x));
        for (auto [key,mask] : col.values) assert(!(mask&160));
        for (Id mask : col.boundaries) assert(!(mask&160));
        checked |= col.x;
    }
    assert(checked==62);
    for (int x : P.group[202][16])
        for (int j : {5,7}) assert(c.scalar(x,P.index(201,18,j)).empty());
    cout << "PASS Y17[1] detects no boundary, Z18[32,128] vanish on the coextension" << endl;
}
