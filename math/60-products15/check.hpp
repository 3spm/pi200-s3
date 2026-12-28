// Use the same signed window as the two tests of section 58.
void check(const Computation& c) {
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    const Row one{0};
    for (int grade : {16,17}) for (int bit : {1,2,4}) {
        if (grade==17 && bit==4) continue;
        int y=unit(185,grade,bit);
        for (int s=15;s<grade;s++) for (int n=183;n<=186;n++)
            for (int x:P.group[n][s]) {
                if (!order.height[x][y]) continue;
                // On the smash the only operation of degree three from
                // this cell to the top pairs with xi_1^3 by Cartan.
                assert(grade==16 && n==183 && s==15);
                for (auto& [k,r]:c.operation(x,y))
                    if (k==alg.base[3]) assert(c.equations.reduce(r).empty());
                for (int m=184;m<=186;m++)
                    for (int a:P.group[m][14]) assert(!order.height[a][x]);
            }
        for (int n=184;n<=186;n++) for (int x:P.group[n][14]) {
            if (n==184 && ((1<<P.cells[x].i)&9)==0) continue;
            assert(order.height[x][y]<=1);
            if (n==186) assert(!order.height[x][y]);
        }
    }
    cout<<"PASS top tests 1,2,4 at U(185,16) and 1,2 at U(185,17)"<<endl;
    for (int b : {2,4,8}) {
        int x=unit(184,15,b);
        for (int n : {183,185}) for (int s : {16,17}) for (int y:P.group[n][s]) {
            bool hit=(b==4 && n==185 && s==17 && P.cells[y].i==3);
            if (!hit) assert(!order.height[x][y]);
            else {
                assert(order.height[x][y]==1);
                auto& op=c.operation(x,y);
                assert(op.size()==1 && op.front().first==alg.base[2]);
                assert(c.equations.reduce(op.front().second)==one);
            }
        }
    }
    cout<<"PASS U(184,15)[2,4,8] gives top columns 0,8,0"<<endl;
}
