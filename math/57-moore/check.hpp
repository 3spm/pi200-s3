#include "q5.hpp"
#include "q2.hpp"
#include "w12.hpp"
#include "first.hpp"
// Ordinary and Moore obstructions with common signed coordinates.
void check(const Computation& c) {
    check_q5(c);
    check_q2(c);
    check_w12(c);
    check_first(c);
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto entry=[&](int x,int y){
        int d=P.degree(x,y);
        assert((d==0 || d==1) && order.height[x][y]<=1);
        const auto& op=c.operation(x,y);
        if (op.empty()) return Row{};
        assert(op.size()==1 && op[0].first==alg.base[d]);
        return c.equations.reduce(op[0].second);
    };
    int x=cell(198,14,4), b=cell(197,14,4), y=cell(197,17,4);
    int z=cell(201,15,2), u=cell(200,18,8);
    Row p=c.equations.reduce(Row{ring.variable(30,2409)});
    // Verify both scalar columns, their second obstructions and all
    // possible later corrections to their third obstructions.
    for (int a:{x,z}) {
        int n=P.cells[a].n, s=P.cells[a].s;
        for(int j=s+1;j<=s+3;j++) for(int o:P.group[n-1][j]) {
            assert(entry(a,o)==((o==y||o==u)?p:Row{}));
            for(int k=s+1;k<j;k++) for(int v:P.group[n][k])
                assert(!order.height[v][o]);
        }
    }
    // The incoming primary operation on the top of M(198,14) is zero.
    for (int i:P.group[198][13]) for (int j:P.group[198][14])
        assert(entry(i,j).empty());
    // The lower unit and its Moore lift pass pages one and two.
    for (int j=15;j<=16;j++) for (int n:{196,197})
        for (int o:P.group[n][j]) assert(entry(b,o).empty());
    // No later primary or second change on the top test of M(197,17).
    for (int s=15;s<=16;s++) for(int n:{197,198})
        for (int v:P.group[n][s]) assert(!order.height[v][y]);
    assert(entry(b,y)==p);
    cout << "PASS scalar U(198,14)[4], scalar U(201,15)[2] and "
         << "Moore Sq^1 U(197,14)[4] all read p2409" << endl;
}
