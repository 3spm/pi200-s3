// Stable consequences of an early five-sphere source.
void check(const Computation& c) {
    using List=vector<int>;
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto col=[&](int s,Id b){return at(197,s,b);};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto anti=[](const List& u){
        for(int x:u)for(int y:u)if(x!=y)assert(!order.height[x][y]);
    };
    auto lift=[&](List u,int t,Id value,Id omit=0){
        anti(u);
        List reached;
        for(int s=16;s<=t;++s)for(int y:P.group[196][s]){
            Row val;
            bool hit=false;
            for(int x:u){
                if(P.cells[x].s>=s)continue;
                assert(order.height[x][y]<=1);
                if(order.height[x][y])hit=true;
                plus_in(val,c.scalar(x,y));
            }
            if(hit)reached.push_back(y);
            if(s==t&&(bit(y)&omit))continue;
            assert(val==(s==t&&(bit(y)&value)?Row{0}:Row{}));
        }
        anti(reached);
    };

    assert(P.group[196][20].size()==5);
    assert(P.group[196][21].size()==5);
    assert(P.group[196][22].size()==4);
    lift({col(16,64)},20,2,20);
    lift({col(18,8)},20,4);
    lift({col(18,1)},20,16);
    lift({col(18,2)},21,2);
    lift({col(18,1),col(18,4)},21,4,16);
    lift({col(19,8)},21,8);
    lift({col(18,16)},22,1,2);
    lift({col(19,16)},22,6);
    lift({col(20,1)},22,2);
    lift({col(20,8)},22,8);
    cout<<"PASS stable incoming at 20, 21 and 22"<<endl;
    auto only=[&](int n,int f,int g,int y,int unit,int op){
        for(int s=f;s<=g;++s)for(int x:P.group[n][s]){
            if(x!=unit){assert(!order.height[x][y]);continue;}
            assert(order.height[x][y]==1&&P.degree(x,y)==op);
            Row a;
            for(auto &[o,q]:c.operation(x,y)){
                assert(o==alg.base[op]);
                plus_in(a,c.equations.reduce(q));
            }
            assert(a==Row{0});
        }
    };
    only(196,21,23,at(195,24,2),at(196,21,1),0);
    for(int x:P.group[197][22])assert(!order.height[at(196,21,16)][x]);
    int y=at(197,23,1);
    only(196,21,22,y,at(196,21,16),2);
    only(198,21,22,y,-1,0);
    cout<<"PASS stable third projection and hidden eta to S(197,23)[1]"<<endl;
}
