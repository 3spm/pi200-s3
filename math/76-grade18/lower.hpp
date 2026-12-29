// Two second differentials before the c_2 product. No chart data.
void check(const Computation& c) {
    auto column = [&](int n, int s, int i) {
        int x = P.index(n, s, i);
        vector<Row> rows;
        for (int y : P.group[n-1][s+2]) {
            assert(P.degree(x,y)==0 && order.height[x][y]<=1);
            assert(P.cells[y].i == int(rows.size()));
            rows.push_back(order.height[x][y] ? c.scalar(x,y) : Row{});
        }
        return rows;
    };
    if (left_stem==45) {
        assert(P.group[60][7].size()==1);
        auto r = column(60,7,0);
        assert(r.size()==1 && r[0]==Row{0});
        cout << "PASS d2 U3(60,7)[1] = [1]" << endl;
    } else {
        assert(left_stem==109 && P.group[126][6].size()==2);
        auto r = column(126,6,1);
        assert(r.size()==4 && r[0].empty() && r[1]==r[2]);
        cout << "PASS d2 U9(126,6)[2] lies in span(6,8)" << endl;
    }
}
