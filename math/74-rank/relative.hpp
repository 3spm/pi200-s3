// All masks in the original ordinary basis. Each interval is checked
// simultaneously, including all bottom and top corrections.
void check(const Computation& c) {
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto X=[&](int s,Id b){return unit(200,s,b);};
    auto Y=[&](int s,Id b){return unit(199,s,b);};
    auto ac=[](const vector<int>& a){
        for(int x:a)for(int y:a)assert(!order.height[x][y]);
    };
    auto entry=[&](int x,int y){
        Row a;
        if(!order.height[x][y])return a;
        assert(order.height[x][y]==1);
        int d=P.degree(x,y);
        assert(d==0 || d==1);
        for(auto& [op,r]:c.operation(x,y)){
            assert(op==alg.base[d]);
            plus_in(a,c.equations.reduce(r));
        }
        return a;
    };
    // Keep the unknown on the top input, to eliminate it with the
    // obstruction at Y30. Its value is immaterial.
    Row z=entry(X(28,4),Y(31,16));
    for(auto [s,t]:{pair{28,31},pair{32,34}}){
        vector<int> src,out;
        for(int n:{199,200})for(int i=s;i<t;i++)for(int x:P.group[n][i])
            for(int j=i+1;j<=t;j++)for(int y:P.group[199][j]){
                if(j==t && t==31 && y!=Y(31,16) && y!=Y(31,32) && y!=Y(31,64))continue;
                if(j==t && t==34 && y!=Y(34,32))continue;
                if(order.height[x][y]){
                    src.push_back(x);
                    out.push_back(y);
                }
                bool alpha=x==Y(28,2) || x==Y(28,4);
                bool u=x==X(28,4);
                bool rho=x==Y(29,2);
                bool one=(y==Y(29,8) && x==Y(28,8))
                    || (y==Y(30,16) && (alpha || u))
                    || (y==Y(31,16) && alpha)
                    || (y==Y(31,32) && (x==Y(28,16) || rho))
                    || (y==Y(31,64) && (rho || u))
                    || (y==Y(34,32) && x==Y(32,2));
                Row expected=one ? Row{0} : Row{};
                if(y==Y(31,16) && (alpha || u))plus_in(expected,z);
                assert(entry(x,y)==expected);
            }
        ac(src);
        ac(out);
    }
    cout<<"PASS [28,31] relative double reads 8, then 6 and 16 modulo corrections"<<endl;
    cout<<"PASS [32,34] relative double reads 2 modulo corrections"<<endl;
}
