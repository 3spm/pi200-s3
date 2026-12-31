// The cone of eta, with stable cells in degrees 196 and 198.
void check(const Computation& c){
    (void)c;
    for(int i:{0,1}){
        int y=P.index(197,17,i);
        for(int n:{196,198})for(int x:P.group[n][15])assert(!order.height[x][y]);
        for(int x:P.group[196][16])assert(!order.height[x][y]);
    }
    cout<<"PASS stable cone test at grade 17"<<endl;
}
