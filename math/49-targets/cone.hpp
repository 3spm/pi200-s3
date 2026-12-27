#include "../51-tail/cone.hpp"
#include "ranks.hpp"
void check(const Computation& c) {
    check_tail_cone(c);
    // Stable indexing f=a-2 on the primary cone, used only on
    // the comparison strip. Mask 2 fails through f=38.
    assert(P.group[196][34].empty() && P.group[196][36].empty());
    assert(P.group[196][35].size()==2);
    assert(targets::ruled_out(c,196,35,2,{{38,1}}));

    // Direct d2 and d3 incoming ranks in the truncated cone.
    auto unit=[](int n,int f,int i){return P.index(n,f,i);};
    int x=unit(197,35,0), z=unit(197,35,1);
    int y=unit(196,37,0), w=unit(196,38,0);
    assert(P.group[196][37].size()==1 && P.group[196][38].size()==1);
    assert(P.group[197][36].empty() && P.group[196][39].empty());
    assert(c.scalar(x,y)==Row{0} && c.scalar(z,y).empty());
    assert(order.height[z][w]==1 && c.scalar(z,w)==Row{0});
    cout << "PASS comparison fiber in degree 196 from a=36 at a=35 has length <= 1" << endl;
}
