// The second summand is a second copy of the ordinary tower shifted up two grades.
void check(const Computation& c){
    auto unit=[](int n,int s,Id b,int shift=0){
        int i=countr_zero(b)+shift*P.nn[n][s];
        int x=P.index(n,s,i);
        assert(P.stable[x]==shift);
        return x;
    };
    int y=unit(199,16,32,1);
    for(int x:{unit(200,13,4),unit(200,13,16)})
        assert(!order.height[x][y]);
    for(int x:P.group[200][14])assert(!order.height[x][y]);
    for(int x:P.group[199][15])assert(!order.height[x][y]);
    cout<<"PASS mixed R on X13[4,16] misses Y14[32], with zero ambiguity"<<endl;
}
