// Primary and secondary Sq1 coefficients in the last two cuts.
void check(const Computation& c) {
    const Row one{0};
    auto bit=[](int j){ return 1u<<P.cells[j].i; };
    auto doubling=[&](int n,int s,int t,Id mask,Id expected){
        int x=P.index(n,s,countr_zero(mask));
        for (int y:P.group[n][t]) {
            assert(order.height[x][y]<=1);
            Row r;
            for (const auto& [op,a]:c.operation(x,y)) {
                assert(op==alg.base[1]);
                plus_in(r,c.equations.reduce(a));
            }
            assert(r==((expected&bit(y))?one:Row{}));
        }
    };
    assert(P.group[200][33].size()==8);
    assert(P.group[200][34].size()==4);
    assert(P.group[200][35].size()==7);
    assert(P.group[200][36].size()==7);
    assert(P.group[199][36].size()==8);
    assert(P.group[199][37].size()==8);
    assert(P.group[201][36].size()==5 && P.group[200][38].size()>=6);
    for (int x:P.group[200][37]) doubling(200,37,38,bit(x),0);
    int z=P.index(201,36,4);
    int out=P.index(200,38,5);
    assert(order.height[z][out]<=1);
    assert(c.scalar(z,out)==one);
    for (int s:{31,32,33,34,35})
        for (int x:P.group[200][s]) doubling(200,s,s+1,bit(x),s==34 && bit(x)==2?64:0);
    for (int x:P.group[199][36]) doubling(199,36,37,bit(x),bit(x)==8?128:0);
    for (int x:P.group[200][35]) for (int y:P.group[199][37]) {
        Id output=bit(x)==1?20:bit(x)==4?4:bit(x)==16?144:0;
        assert(order.height[x][y]<=1);
        assert(c.scalar(x,y)==((output&bit(y))?one:Row{}));
    }
    for (Id mask:{2,128}) {
        int x=P.index(200,33,countr_zero(mask));
        for (int s:{34,35}) for (int y:P.group[199][s]) {
            assert(order.height[x][y]<=1);
            assert(c.scalar(x,y).empty());
        }
        doubling(200,33,35,mask,mask==2?8:32);
    }
    cout<<"PASS primary doubles from X31 through X35 and Y36"<<endl;
    cout<<"PASS secondary doubles X33[2,128] to X35[8,32]"<<endl;
    cout<<"PASS d2 from X35 on 1,4,16 is 20,4,144"<<endl;
    cout<<"PASS h0 on X37 vanishes and d2 from Z36[16] has bit 32"<<endl;
}
