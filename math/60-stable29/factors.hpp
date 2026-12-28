#include "ranks.hpp"

// In this height-two interval the binary composite is zero. Read both
// factors of every summand in the same calculation as the q test.
void product_test(const Computation& c,const Row& q) {
    auto S=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto add=[](Row a,const Row& b){plus_in(a,b);return a;};
    const Row zero{}, one{0};
    Row A=rank3(c,122,15), B=rank3(c,87,13);
    int x=S(193,26,1), y=S(191,33,2);
    assert(order.height[x][y]==2);
    vector<int> found;
    c.middle(x,y,left_stem,right_stem,[&](int z){
        assert(P.cells[z].n==192);
        assert(order.height[x][z]==1 && order.height[z][y]==1);
        found.push_back(z);
    });
    vector<int> expected;
    auto entry=[&](int s,Id b,Row f,Row g){
        int z=S(192,s,b);
        expected.push_back(z);
        assert(c.scalar(x,z)==f && c.scalar(z,y)==g);
    };
    entry(29,1,A,add(one,B));
    entry(29,2,add(one,A),one);
    entry(29,4,one,zero);
    entry(29,8,zero,one);
    entry(29,32,A,zero);
    entry(30,2,c.scalar(x,S(192,30,2)),zero);
    entry(31,8,add(one,q),one);
    assert(found==expected);
    cout<<"PASS the seven two-step composites sum to A*B + q"<<endl;
}
