// Starting the cone one step earlier retains one more incoming image.
void check_tail_cone(const Computation& c) {
    assert(P.group[197][32].size()==3 && P.group[197][33].empty());
    assert(P.group[196][34].empty() && P.group[196][35].size()==2);
    int a=P.index(197,32,1), b=P.index(197,32,2);
    for (int y:P.group[196][35]) {
        assert(order.height[a][y]<=1 && order.height[b][y]<=1);
        Row r=c.scalar(a,y);
        plus_in(r,c.scalar(b,y));
        assert(r==(P.cells[y].i==0 ? Row{0} : Row{}));
    }
    cout << "PASS d3 from 6 at (197,32) to 1 at (196,35) in the comparison fiber" << endl;
}
