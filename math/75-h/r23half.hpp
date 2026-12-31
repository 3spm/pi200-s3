void check(const Computation& c) {
    const int x=P.index(200,35,5);
    const int y=P.index(199,38,P.nn[199][38]+4);
    assert(!P.stable[x] && P.stable[y]);
    for (int z:P.group[199][37])
        if (P.stable[z]) assert(c.scalar(x,z).empty());
    assert(order.height[x][y]<=1 && c.scalar(x,y).empty());
    cout << "PASS R from X35[32] misses Y36[16]" << endl;
}
