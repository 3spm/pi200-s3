// The two paid incoming columns and the possible raw symbols.
void check_symbols23(const Computation& c) {
    auto cell=[](int n,int s,int i){return P.index(n,s,i);};
    auto scalar=[&](int x,int y) {
        assert(order.height[x][y]<=1);
        return order.height[x][y]?c.scalar(x,y):Row{};
    };
    assert(P.group[200][23].size()==5);
    for(int i:{0,3}){
        int z=cell(201,20,i);
        for(int y:P.group[200][22])assert(!order.height[z][y]);
        for(int y:P.group[200][23])
            assert(scalar(z,y)==((P.cells[y].i==i+1)?Row{0}:Row{}));
    }
    for(int x:P.group[201][21])for(int y:P.group[200][23])
        assert(scalar(x,y).empty());
    for(int i:{2,5}){
        int y=cell(199,26,i);
        for(int x:P.group[200][24])assert(!order.height[x][y]);
        for(int x:P.group[200][23]){
            int j=P.cells[x].i;
            assert(scalar(x,y)==((i==2 ? j==0 : j==2||j==3)?Row{0}:Row{}));
        }
    }
    cout<<"PASS two paid symbols and the test at X23[4]"<<endl;
}
