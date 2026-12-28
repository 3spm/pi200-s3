#include "factors.hpp"
// Signed sphere tests in the Lin basis. All bracket labels are unit masks.
void check(const Computation& c) {
    auto S=[](int n,int s,Id mask) {assert(has_single_bit(mask)); return P.index(n,s,countr_zero(mask));};
    auto bit=[](int x) {return 1u<<P.cells[x].i;};
    const Row zero{},one{0};
    auto column=[&](int x,int n,int s,Id a) {
        for (int y:P.group[n][s]) {
            assert(order.height[x][y]<=1);
            assert(c.scalar(x,y)==(a&bit(y)?one:zero));
        }
    };
    int u=S(195,28,4), t=S(194,35,2);
    assert(P.group[194][35].size()==2);
    assert(order.height[u][t]==1);
    auto q=c.scalar(u,t);
    product_test(c,q);
    for(int y:P.group[195][29]) assert(!order.height[u][y]);
    for(int y:P.group[194][31]) assert(!order.height[u][y]);
    assert(P.group[195][29].size()==7);
    for(int x:P.group[195][29])
        column(x,194,31,bit(x)==8 ? 2 : bit(x)==64 ? 8 : 0);
    for(int s=29;s<=33;s++) for(int x:P.group[195][s]) {
        if(s==29 && (bit(x)==8 || bit(x)==64)) continue;
        assert(order.height[x][t]<=1);
        assert(c.scalar(x,t).empty());
    }
    for(int x:P.group[194][35]) column(x,193,37,8);
    cout<<"PASS the stable d7 on S(195,28)[4] has bit 2 equal to q, with no earlier image there"<<endl;

    int a=S(194,27,2), v=S(194,29,1), w=S(193,30,4), y=S(193,33,4);
    assert(!order.height[a][v] && !order.height[v][w]);
    for(int x:{a,v}) for(int s=P.cells[x].s+1;s<=31;s++)
        column(x,193,s,s==31 ? 4 : 0);
    for(int z:P.group[194][28]) assert(!order.height[z][S(193,31,4)]);
    for(int z:P.group[194][29]) if(z!=v) assert(!order.height[z][S(193,31,4)]);
    assert(P.group[193][32].size()==5);
    Row r,b;
    for(int z:P.group[193][32]) {
        assert(order.height[a][z]<=1 && order.height[v][z]<=1);
        Row val=c.scalar(a,z);
        plus_in(val,c.scalar(v,z));
        if(bit(z)==1) r=val;
        if(bit(z)==2) b=val;
        assert(val==(bit(z)==1||bit(z)==16 ? r : bit(z)==2||bit(z)==4 ? b : zero));
    }
    for(int i:{2,16,128}) {
        int z=S(194,30,i);
        assert(!order.height[a][z] && !order.height[v][z]);
        column(z,193,32,i==2?1:i==16?6:16);
    }
    for(int s=28;s<=31;s++) for(int x:P.group[194][s]) {
        assert(order.height[x][y]<=1);
        assert(c.scalar(x,y)==(x==v?one:zero));
    }
    assert(order.height[a][y]==2);
    int count=0;
    c.middle(a,y,193,194,[&](int z){++count;assert(z==w);});
    assert(count==1 && c.scalar(a,w).empty());
    Row target=c.scalar(a,y);
    plus_in(target,one);
    assert(target==q);
    assert(P.group[193][33].size()==4);
    for(int x:P.group[193][33]) column(x,192,35,bit(x)==8?48:bit(x)==2?0:4);
    column(S(194,31,1),193,33,2);
    cout<<"PASS the stable d6 on S(194,27)[2] has bit 4 equal to q, with no earlier image there"<<endl;
}
