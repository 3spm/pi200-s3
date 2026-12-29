// Direct tests for the two third differentials. All masks here are units
// in the supplied basis. The target check uses a basis change at (159,12).
void check(const Computation& c) {
    auto verify = [&](int n,int s,int i,int r,int dim,Id expected,Id skip=0) {
        int x=P.index(n,s,i);
        auto& ys=P.group[n-1][s+r];
        assert(ys.size()==dim);
        for (int y:ys) {
            Id bit=1u<<P.cells[y].i;
            if (skip&bit) continue;
            assert(P.degree(x,y)==0 && order.height[x][y]<=1);
            Row t=order.height[x][y] ? c.scalar(x,y) : Row{};
            assert(t==((expected&bit) ? Row{0} : Row{}));
        }
    };
    if (left_stem==118) {
        verify(124,7,0,2,5,8);
        verify(165,10,3,2,9,0);
        verify(165,10,3,3,7,0);
        cout<<"PASS S4 mask 8 reaches page four"<<endl;
    } else {
        assert(left_stem==143);
        verify(159,12,1,2,10,0);
        verify(159,12,1,3,4,0,8);
        for(int x:P.group[159][13])
            verify(159,13,P.cells[x].i,2,4,0,8);
        cout<<"PASS S9 mask 1058 has third image in span(8)"<<endl;
    }
}
