// Bracket labels in the proof are unit masks. P.index takes bit positions.
void check(const Computation& c) {
    const int u=P.index(201,14,2), v=P.index(201,14,0), w=P.index(201,13,2);
    const int a=P.index(200,18,3), b=P.index(200,19,3);
    for (int x : {u,v,w}) {
        for (int s=P.cells[x].s+1; s<=18; ++s) {
            for (int y : P.group[200][s]) {
                assert(order.height[x][y]<=1);
                if (y!=a) assert(c.scalar(x,y).empty());
            }
        }
        assert(order.height[x][b]<=1);
    }
    assert(!order.height[a][b]);
    Row sum=c.scalar(u,a);
    plus_in(sum,c.scalar(v,b));
    plus_in(sum,c.scalar(w,b));
    assert(sum==Row{0});
    cout<<"PASS A3 + B1 + B6 = 1 in the common coordinates"<<endl;
}
