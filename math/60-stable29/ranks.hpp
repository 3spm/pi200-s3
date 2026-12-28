// Read the rank itself, without identifying coordinates in a chart basis.
// In each row all columns but the first lie off the d3 in question.
Row rank3(const Computation& c, int n, int s, Id target=1) {
    assert(P.group[n][s].size()==2 && has_single_bit(target));
    int first=P.index(n,s,0), second=P.index(n,s,1);
    int y=P.index(n-1,s+3,countr_zero(target));
    for(int x:{first,second})for(int z:P.group[n-1][s+2]){
        assert(order.height[x][z]<=1);
        bool hit=n==122 && x==second && P.cells[z].i==3;
        assert(c.scalar(x,z)==(hit?Row{0}:Row{}));
    }
    if(n==122)assert(!c.scalar(second,P.index(121,17,3)).empty());
    for(int x:P.group[n][s+1])for(int z:P.group[n-1][s+3]){
        assert(order.height[x][z]<=1 && c.scalar(x,z).empty());
    }
    for(int x:{first,second})for(int z:P.group[n-1][s+3]){
        assert(order.height[x][z]<=1);
        if(x!=first || z!=y)assert(c.scalar(x,z).empty());
    }
    assert(order.height[first][y]==1);
    return c.scalar(first,y);
}
