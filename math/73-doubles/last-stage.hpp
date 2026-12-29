// lambda = 1 by section 62. All incoming second columns miss bit 1.
if(g==3){
    int x=P.index(200,33,1),y=P.index(199,36,0);
    assert(order.height[x][y]<=1);
    for(int a:P.group[200][34])assert(!order.height[a][y]);
    for(int b:P.group[199][35]){
        assert(order.height[x][b]<=1);
        if(values[2][0].count(pair_key(x,b)))
            for(auto& [v,q]:values[2][0].at(pair_key(x,b)))
                assert(!v && equations.reduce(q).empty());
    }
    Row r{0};
    if(values[3][0].count(pair_key(x,y)))
        for(auto& [v,q]:values[3][0].at(pair_key(x,y))){
            assert(!v);plus_in(r,q);
        }
    equations.add(r);
}
#include "../67-chi/refine.hpp"
