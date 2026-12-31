// Early stable connecting classes used for the reduction through grade 19.
void check(const Computation& c){
    auto cell=[](int n,int s,Id m){return P.index(n,s,countr_zero(m));};
    auto X=[&](int s,Id m){return cell(196,s,m);};
    auto V=[&](int s,Id m){return cell(197,s,m);};
    int a=V(15,1),b=V(15,4),d=V(15,8),e=V(15,64);
    const Row one{0};
    vector<int> in{a,b,d,e},out;
    for(int s=16;s<=19;++s)for(int y:P.group[196][s])
        if(any_of(in.begin(),in.end(),[&](int x){return order.height[x][y];}))
            out.push_back(y);
    for(int x:in)for(int z:in)assert(!order.height[x][z]);
    for(int y:out){
        for(int z:out)assert(!order.height[y][z]);
        for(int x:in)assert(order.height[x][y]<=1&&!order.height[y][x]);
        assert(y==X(18,8)||P.cells[y].s==19);
    }
    Row r=c.scalar(d,X(18,8));
    plus_in(r,c.scalar(e,X(18,8)));
    assert(r==one);
    for(int x:in){
        assert(c.scalar(x,X(19,1)).empty());
        assert(c.scalar(x,X(19,32))==c.scalar(x,X(18,8)));
        assert(c.scalar(x,X(19,4))==(x==b?one:Row{}));
        if(x!=b)assert(c.scalar(x,X(19,8))==(x==a?one:Row{}));
    }
    int h=V(17,1);
    for(int y:P.group[196][19]){
        assert(order.height[h][y]<=1);
        if(y!=X(19,64))assert(c.scalar(h,y)==(y==X(19,2)?one:Row{}));
    }
    auto test=[&](int t,Id bit,Id m){
        int y=cell(195,t,bit);
        for(int s=19;s<t;++s)for(int x:P.group[196][s]){
            if(x==X(19,m))assert(order.height[x][y]==1&&c.scalar(x,y)==one);
            else if(s>19||x==X(19,1)||x==X(19,16)||x==X(19,32)||x==X(19,64))
                assert(!order.height[x][y]);
        }
    };
    test(21,16,32);
    test(22,1,1);
    auto hit=[&](int s,Id mask,int t,Id m,Id free=0) {
        vector<int> input,output;
        for(int x:P.group[197][s])if(mask&(Id(1)<<P.cells[x].i))input.push_back(x);
        for(int i=s+1;i<=t;++i)for(int y:P.group[196][i]){
            bool seen=false;
            Row value;
            for(int x:input){
                assert(order.height[x][y]<=1);
                seen|=order.height[x][y]!=0;
                plus_in(value,c.scalar(x,y));
            }
            if(seen)output.push_back(y);
            Id bit=Id(1)<<P.cells[y].i;
            if(i==t && (free&bit))continue;
            assert(value==(i==t&&(m&bit)?one:Row{}));
        }
        for(int y:output)for(int z:output)assert(!order.height[y][z]);
    };
    hit(16,64,20,2,16);
    hit(18,8,20,4);
    hit(18,1,20,16);
    hit(18,2,21,2);
    hit(18,5,21,4,16);
    hit(19,8,21,8);
    hit(18,16,22,1,2);
    hit(19,16,22,6);
    hit(20,1,22,2);
    hit(20,8,22,8);
    cout<<"PASS stable connecting lifts through 22"<<endl;
    cout<<"PASS moving stable units at 18 and 19 to the span of 16 and 64"<<endl;
}
