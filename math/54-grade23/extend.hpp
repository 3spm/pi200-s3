// Common corrections starting at 18 for all three nu products.
void check_extend(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto ac=[](const vector<int>& v){for(int x:v)for(int y:v)assert(!order.height[x][y]);};
    auto Y=[&](int j,Id b){return cell(199,j,b);};
    auto T=[&](int j,Id b){return cell(198,j,b);};
    const Row zero{},one{0};
    auto entry=[&](int x,int y){
        if(P.cells[x].s>=P.cells[y].s||!order.height[x][y])return Row{};
        int d=P.degree(x,y);
        assert(d>=0 && d<=c.stored_width(P.gap(x,y)));
        assert(order.height[x][y]==1);
        Row r;
        for(auto& [a,v]:c.operation(x,y,0)) if(a==alg.base[d])plus_in(r,c.equations.reduce(v));
        return r;
    };
    // Every member of the upward closure of these inputs in stem 198
    // is a direct endpoint. Compare the scalar rows there.
    auto calc=[&](const vector<int>& ins,int end,Id out){
        vector<int> targets;
        ac(ins);
        for(int j=P.cells[ins[0]].s+1;j<=end;j++)for(int y:P.group[198][j]){
            bool used=false;
            Row r;
            for(int x:ins){
                if(order.height[x][y])used=true;
                plus_in(r,entry(x,y));
            }
            if(used)targets.push_back(y);
            assert(r==((j==end && ((1u<<P.cells[y].i)&out))?one:zero));
        }
        ac(targets);
    };
    for (int j:{21,22}) assert(P.group[198][j].size()==3);
    calc({Y(18,4)},21,6);
    calc({Y(19,4)},21,4);
    calc({Y(19,2)},22,2);
    calc({Y(20,2)},22,4);
    calc({Y(19,1)},23,8);
    assert(P.group[198][23].size()==4 && P.group[198][24].empty());
    for(int i:{1,2,4,8})for(int b:{1,2}){
        bool set=(i==1 || (i==2 && b==1));
        assert(entry(T(23,i),cell(197,25,b))==(set?one:zero));
    }
    int m=Y(18,16), n=Y(20,2);
    ac({m,n});
    vector<int> targets;
    Row p=entry(m,T(22,4));
    Row opposite=p;plus_in(opposite,one);
    for(int j=19;j<=23;j++)for(int y:P.group[198][j]){
        if(order.height[m][y]||order.height[n][y])targets.push_back(y);
        bool final=y==T(23,4)||y==T(23,8);
        assert(entry(m,y)==(y==T(22,4)?p:final?opposite:zero));
        assert(entry(n,y)==((y==T(22,4)||final)?one:zero));
    }
    ac(targets);
    cout<<"PASS corrections for Y through grade 24"<<endl;
}
