// The two tests are separate signed windows. No signs are shared across windows.
void check(const Computation& c) {
    const Row one{0};
    auto at=[](int n,int s,Id k){return P.index(n,s,countr_zero(k));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto col=[&](int x,int y) {
        assert(order.height[x][y]<=1);
        return c.equations.reduce(c.scalar(x,y));
    };
    if constexpr(right_stem==191) {
        // Direct tests on a possible lift from grade 20.
        int e=at(175,25,2);
        Row q=col(at(185,25,2),at(184,28,16));
        vector<int> I;
        for(int s=20;s<=24;++s) for(int x:P.group[176][s]) {
            if(order.height[x][e]) I.push_back(x);
            assert(col(x,e)==(s==20 && (bit(x)&28) ? q : Row{}));
        }
        for(int x:I) for(int y:I) assert(!order.height[x][y]);
        for(int x:P.group[176][20]) for(int y:P.group[175][22]) {
            Id v=bit(x)==8 ? 3 : bit(x)==16 ? 2 : 0;
            assert(col(x,y)==(v&bit(y) ? one : Row{}));
        }
        // The chart forces a nonzero third image. The second image
        // contains 32, so q is its only possible surviving coordinate.
        for(int x:P.group[185][25]) {
            for(int y:P.group[184][27])
                assert(col(x,y)==(bit(x)==4 && bit(y)==4 ? one : Row{}));
            if(bit(x)==4) continue;
            for(int y:P.group[184][28]){
                if(bit(x)==2 && bit(y)==32){assert(order.height[x][y]<=1);continue;}
                assert(col(x,y)==(bit(x)==2 && bit(y)==16 ? q : Row{}));
            }
        }
        for(int y:P.group[184][28])
            assert(col(at(185,26,2),y)==(bit(y)==32 ? one : Row{}));
        cout<<"PASS shared third and fifth coefficient, with all corrections"<<endl;
    } else {
        // The cone of nu has bottom in stem 193 and top in stem 197.
        // Test the single leading unit and all later independent inputs.
        vector<int> xs{at(193,23,1)};
        for(int x:P.group[193][24])xs.push_back(x);
        for(int x:xs) for(int n:{192,196}) for(int s:{24,25})
            for(int y:P.group[n][s]){
                if(!order.height[x][y]) continue;
                assert(order.height[x][y]==1);
                if(n==192) assert(col(x,y).empty());
                else {
                    assert(P.degree(x,y)==4);
                    for(auto& [k,a]:c.operation(x,y))
                        if(k==alg.base[4])assert(c.equations.reduce(a).empty());
                }
            }
        cout<<"PASS nu cone on the first g column and every correction through 25"<<endl;
    }
}
