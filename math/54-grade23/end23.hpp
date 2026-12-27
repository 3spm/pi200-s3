// Three tests for the grade-23 endpoint.
// coextension uses d=3 at gap 2. W test uses d=0 at gap 8.
void check_first23(const Computation &c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto ac=[](const vector<int>& a){for(int x:a) for(int y:a) assert(!order.height[x][y]);};
    const Row one{0},zero{};
    auto entry=[&](int x,int y,int i=0) {
        int d=P.degree(x,y);
        assert(d>=0 && d<=c.stored_width(P.gap(x,y)));
        Row a;
        assert(order.height[x][y]<=1);
        if(order.height[x][y]) for(auto& [v,w]:c.operation(x,y))
            if(v==alg.base[d]+i) plus_in(a,c.equations.reduce(w));
        return a;
    };
    int u=cell(202,17,1);
    int low=cell(201,21,2);
    for(int j=17;j<=20;j++) for(int x:P.group[202][j]){
        if(x==u)assert(entry(x,low)==one);
        else assert(!order.height[x][low]);
    }
    // Obstruction in stem 201 of any W lift supported above the low bits.
    int a=cell(201,22,2),b=cell(201,22,4),d=cell(201,23,2),
        e=cell(201,23,32),r=cell(201,25,1),s=cell(201,25,4);
    vector<int> tests{a,b,d,e,r,s},inputs;
    ac(tests);
    auto W=[&](int j,Id x){return cell(202,j,x);};
    for(int j=17;j<=24;j++)for(int x:P.group[202][j]){
        if(j==17 && P.cells[x].i<3) continue;
        bool used=false;
        for(int y:tests)if(order.height[x][y])used=true;
        if(!used)continue;
        inputs.push_back(x);
        auto row=[&](int y){return j>=P.cells[y].s?zero:entry(x,y);};
        assert(row(d)==(x==W(18,1)?one:zero));
        assert(row(b)==(x==W(19,2)?one:zero));
        if(x==W(18,1) || x==W(19,2))continue;
        bool g=x==W(18,4)||x==W(18,8)||x==W(18,16)||x==W(20,1);
        bool left=g||x==W(18,32)||x==W(19,1),right=g||x==W(19,16);
        assert(row(a)==(left?one:zero) && row(e)==(right?one:zero));
        for(int y:{r,s}) {
            Row t=row(y);
            if(left)plus_in(t,entry(W(18,32),y));
            if(right)plus_in(t,entry(W(19,16),y));
            if(x!=W(19,1))assert(t.empty());
        }
    }
    ac(inputs);
    Row m;
    for(int x:{W(18,32),W(19,1)}) for(int y:{r,s}) plus_in(m,entry(x,y));
    assert(m==one);
    // The hidden eta product through 25.
    for(int x:P.group[200][23]){
        for(int y:P.group[201][24])assert(entry(x,y).empty());
        for(int y:{r,s})assert(entry(x,y)==(x==cell(200,23,4)?one:zero));
    }
    for(int n:{200,202}) for(int x:P.group[n][24])
        for(int y:{r,s})assert(!order.height[x][y]);
    cout<<"PASS coextension and obstruction into Z25 on bits 1,4"<<endl;
}
