void check(const Computation& c) {
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto X=[&](int s,Id b){return unit(200,s,b);};
    auto Y=[&](int s,Id b){return unit(199,s,b);};
    auto Z=[&](int s,Id b){return unit(201,s,b);};
    auto ac=[](const vector<int>& a){
        for(int x:a)for(int y:a)assert(!order.height[x][y]);
    };
    // Bottom at 28 normalized by the three known boundaries.
    vector<int> bottom{Y(28,2),Y(28,4)};
    for(int s=29;s<=31;s++)for(int x:P.group[199][s])bottom.push_back(x);
    vector<int> pinch{Z(27,8),Z(28,8),Z(29,1)};
    vector<int> src=bottom;
    for(int x:pinch)src.push_back(x);
    for(int x:src)for(int z:pinch)assert(!order.height[x][z]);
    for(int x:src)assert(!order.height[x][Y(29,4)]);
    for(int x:pinch)for(int y:bottom)assert(!order.height[x][y]);
    vector<int> used,out;
    for(int x:src) {
        bool hit=false;
        for(int t=28;t<=32;t++)for(int y:P.group[200][t]){
            if(t==32 && y!=X(32,1) && y!=X(32,4))continue;
            if(t<=P.cells[x].s)continue;
            bool expected=((x==Y(28,2) || x==Y(28,4)) && y==X(30,16))
                || (x==Y(29,4) && y==X(30,64))
                || (x==Z(27,8) && (y==X(30,16)||y==X(31,2)||y==X(31,4)))
                || (x==Z(28,8) && (y==X(30,64)||y==X(32,4)))
                || (x==Z(29,1) && (y==X(31,2)||y==X(31,4)||y==X(32,4)));
            assert(order.height[x][y]<=1);
            if(!order.height[x][y]){assert(!expected);continue;}
            hit=true;
            out.push_back(y);
            int d=P.degree(x,y);
            assert(d==0 || d==2);
            Row r;
            for(auto& [op,row]:c.operation(x,y)){
                assert(op==alg.base[d]);
                plus_in(r,c.equations.reduce(row));
            }
            assert(r==(expected?Row{0}:Row{}));
        }
        if(hit)used.push_back(x);
    }
    ac(used);
    ac(out);
    for(int t:{30,31})for(int n:{199,200})for(int x:P.group[n][t])
        for(int y:{X(32,1),X(32,4)})assert(!order.height[x][y]);
    cout<<"PASS eta on F28 has no symbol through 31 after correction"<<endl;
    cout<<"PASS its test [5] at X32 is the sum of Y28[6] and Y29[4]"<<endl;
}
