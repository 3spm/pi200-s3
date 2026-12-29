// Primary right products from X34[6] with short incoming representatives.
void check(const Computation& c) {
    auto bit=[](int j){return 1u<<P.cells[j].i;};
    auto column=[&](int n,int s,Id b,int gap,Id expected,Id free=0){
        assert(b < (1u<<P.group[n+1][s-gap].size()));
        assert((expected|free) < (1u<<P.group[n][s].size()));
        for(int y:P.group[n][s])if(!(free&bit(y))){
            Row r;
            for(int x:P.group[n+1][s-gap])if(b&bit(x)){
                assert(order.height[x][y]<=1);
                plus_in(r,c.scalar(x,y));
            }
            assert(r==((expected&bit(y))?Row{0}:Row{}));
        }
    };
    column(200,35,12,2,64);
    column(202,36,72,2,64);
    column(210,40,24,2,512);
    cout<<"PASS three primary products are second boundaries"<<endl;
    for(int n:{201,209}){
        int s=n==201?35:39;
        Id first=n==201?4:2, carry=n==201?2:32;
        column(n,s-1,first,2,carry);
        column(n,s-1,first*2,2,carry);
        column(n,s,first*3,3,256,8+32+64);
        for(int y:P.group[n][s]){
            int x=P.index(n,s-1,countr_zero(carry));
            assert(c.operation(x,y).empty());
        }
        column(n,s,n==201?2:4,2,8);
        column(n,s,n==201?8:16,2,32);
        column(n,s,n==201?16:32,2,64);
    }
    cout<<"PASS two more primary products are third boundaries modulo second images"<<endl;
}
