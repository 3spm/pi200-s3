// Project to the predecessors of X18[1]. The one possible source
// at Z12 is removed using the actual lift of its first unit.
void check_grade18() {
    int y=P.index(200,18,0);
    assert(P.group[201][12].size()==2);
    assert(!order.height[P.index(201,12,1)][y]);
    for (int n:{200,201}) for (int s=13; s<18; ++s)
        for (int x:P.group[n][s]) assert(!order.height[x][y]);
    cout << "PASS X18[1] detects neither a double nor an incoming boundary" << endl;
}
