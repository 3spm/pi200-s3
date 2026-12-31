// The one input on S11 not settled by the h_4 and h_5 products.
void check(const Computation& c) {
    assert(left_stem==137 && P.group[164][8].size()==4);
    assert(P.group[163][10].size()==11);
    int x=P.index(164,8,1);
    for (int y:P.group[163][10]) {
        assert(P.degree(x,y)==0 && order.height[x][y]<=1);
        if (order.height[x][y]) assert(c.scalar(x,y).empty());
    }
    cout<<"PASS d2 on U11(164,8)[2] is zero"<<endl;
}
