// Direct entries for a specific Moore lift and its eta product.
void check(const Computation& c) {
    const Row one{0}, zero{};
    auto u=[](int n,int s,Id a){return P.index(n,s,countr_zero(a));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto at=[&](int x,int y) {
        Row r;
        if(!order.height[x][y])return r;
        int d=P.degree(x,y);
        assert(order.height[x][y]==1 && d>=0 && d<=c.stored_width(P.gap(x,y)));
        for(auto &[k,a]:c.operation(x,y))
            if(k==alg.base[d])plus_in(r,c.equations.reduce(a));
        return r;
    };
    auto col=[&](int x,int n,int s,Id m){
        Id mask=0;
        for(int y:P.group[n][s]){
            mask|=bit(y);
            if(at(x,y)!=((bit(y)&m)?one:zero)){
                cerr<<"wrong column to "<<n<<" "<<s<<" "<<bit(y)<<endl;
                for (auto k: at(x,y))cerr<<k<<" ";
                cerr<<endl;
                assert(false);
            }
        }
        assert((m&mask)==m);
    };
    if(first_grade==9) {
        int y=u(199,12,1);
        for(int s=13;s<=16;s++){
            col(y,198,s,s==16?1152:0);
            if(s<=15)col(y,200,s,s==13?32:0);
        }
        for(int s:{14,15})for(int x:P.group[200][s])
            assert(!order.height[u(200,13,32)][x] && !order.height[y][x]);
        cout<<"PASS Y12[1] through 15, obstruction T16[1152], eta X13[32] through 15"<<endl;
    } else if(first_grade==8){
        assert(P.group[194][11].size()==4);
        for(int x:P.group[194][11]){
            col(x,194,12,bit(x)==1?8:bit(x)==2?12:bit(x)==4?4:16);
            col(x,193,13,bit(x)==4?16:0);
        }
        col(u(197,12,4),196,14,64);
        col(u(195,13,4),194,15,0);
        col(u(195,13,4),196,14,64);
        for(int t=12;t<=15;t++)for(int n:{194,196})col(u(195,11,4),n,t,0);
        cout<<"PASS S194.11 h0 and d2, S195.11[4] with zero eta, S197.12[4] d2"<<endl;
    } else {
        assert(first_grade==10);
        auto v=[&](int s,Id j){return u(195,s,j);};
        auto w=[&](int s,Id j){return u(196,s,j);};
        for(int x:P.group[195][12]){
            col(x,194,14,0);
            col(x,194,15,bit(x)==1?8:bit(x)==8?64:0);
        }
        for(int x:P.group[195][13])col(x,194,15,bit(x)==64?2:0);
        vector<int> src;
        for(int s:{12,13,14})for(int x:P.group[195][s]){
            if((s==12 && (bit(x)&9)) || (s==13 && bit(x)==64))continue;
            src.push_back(x);
            for(int t=s+1;t<=14;t++)
                col(x,196,t,x==v(13,4)?16:x==v(13,8)?64:x==v(13,16)?8:0);
            assert(at(x,w(15,4)).empty());
            assert(at(x,w(15,8))==(x==v(13,8)?one:zero));
            auto a=at(x,w(15,1));
            if(x!=v(12,16))assert(a.empty());
            plus_in(a,at(x,w(15,16)));
            assert(a==(x==v(13,4)?one:zero));
            at(x,w(15,2));
        }
        for(int x:src)for(int y:src)assert(!order.height[x][y]);
        for(int x:P.group[196][14])for(int y:P.group[196][15])assert(!order.height[x][y]);
        for(int s:{14,15,16})for(int x:P.group[196][s]){
            if(s==14 && !(bit(x)&88))continue;
            assert(at(x,v(17,2))==(x==w(14,64)?one:zero));
        }
        int p=u(197,12,1);
        for(int y:P.group[196][14])if(bit(y)!=16)assert(at(p,y).empty());
        assert(at(p,w(15,1)).empty() && at(p,w(15,4)).empty());
        for(int x:P.group[197][13])col(x,196,15,0);
        for(int j:{2,8})at(p,w(15,j));
        cout<<"PASS Moore eta through 15, test at 17, correction from M197.12"<<endl;
    }
}
