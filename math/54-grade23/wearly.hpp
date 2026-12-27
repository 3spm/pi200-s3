// Earlier signed window as in section 45. d=0 through gap six, Sq^2 through gap four.
void check_wearly(const Computation &c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto ac=[](const vector<int>& v){for(int x:v)for(int y:v)assert(!order.height[x][y]);};
    auto Y=[&](int j,Id b){return cell(199,j,b);};
    auto X=[&](int j,Id b){return cell(200,j,b);};
    auto Z=[&](int j,Id b){return cell(201,j,b);};
    auto W=[&](int j,Id b){return cell(202,j,b);};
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
    for(int y:P.group[199][14])assert(entry(X(12,2),y).empty());
    // Any obstruction at 17 and 18 has zeros on these four bits.
    vector<int> outputs{Y(17,1),Y(18,1),Y(18,2),Y(18,4)};
    ac(outputs);
    for(int j=12;j<=16;j++)for(int x:P.group[200][j]){
        if(j==12&&x!=X(12,2))continue;
        for(int y:outputs)assert(entry(x,y).empty());
    }
    for(int x:P.group[199][17])for(int y:P.group[199][18])assert(!order.height[x][y]);
    // The corrections permit independent adjustment of Y17[2], Y17[8], Y18[16].
    int a=X(13,8),b=X(14,4),d=X(14,2),e=X(15,1);
    ac({a,b,d,e});
    for(int j=14;j<=16;j++)for(int y:P.group[199][j]){
        for(int x:{a,b,d,e}){
            bool set=(x==a||x==b)&&y==Y(16,256);
            assert(entry(x,y)==(set?one:zero));
        }
    }
    ac({Y(16,256),Y(17,2),Y(17,8),Y(18,16)});
    for(int x:{a,b,d,e}){
        assert(entry(x,Y(17,2))==(x==e?zero:one));
        if(x!=a)assert(entry(x,Y(17,8))==(x==e?one:zero));
        assert(entry(x,Y(18,16))==(x==a?one:zero));
    }
    // eta Y through 19 only produces the paid bit 4.
    for(int j:{18,19})for(int y:P.group[200][j]){
        assert(!order.height[Y(17,4)][y]);
        if(j==19){
            assert(entry(Y(18,32),y).empty());
            assert(entry(Y(18,64),y)==(y==X(19,4)?one:zero));
        }
    }
    // eta x has only bits 32 and 64 available in Z14.
    int z=Z(13,32);
    for(int y:P.group[201][13])assert(entry(X(12,2),y)==(y==z?one:zero));
    for(int y:P.group[201][14])if(y!=Z(14,32)&&y!=Z(14,64)){
        assert(!order.height[z][y]);
        assert(entry(X(12,2),y).empty());
        for(int x:P.group[200][13])assert(entry(x,y).empty());
        for(int x:P.group[202][12])assert(entry(x,y).empty());
    }
    for(int x:P.group[201][13])for(int y:P.group[201][14])assert(!order.height[x][y]);
    auto skip=[&](int j,int x){return (j==13&&x!=z)||(j==14&&x!=Z(14,32)&&x!=Z(14,64));};
    for(int j=13;j<=16;j++)for(int x:P.group[201][j])if(!skip(j,x)){
        if(x==Z(15,1))assert(entry(x,X(17,2))==one);
        else assert(!order.height[x][X(17,2)]);
    }
    // Read eta z in W15, W16 and three coordinates in W17.
    for(int y:P.group[202][14])assert(!order.height[z][y]);
    vector<int> ins,tests{W(17,1),W(17,2),W(17,4)};
    for(int j:{15,16})for(int y:P.group[202][j])tests.push_back(y);
    ac(tests);
    for(int n:{201,203})for(int j=13;j<=16;j++)for(int x:P.group[n][j]){
        if(n==201&&(skip(j,x)||x==Z(15,1)))continue;
        if(n==203&&j<=14)continue; // choose the null through grade 14
        bool used=false;
        for(int y:tests)if(order.height[x][y])used=true;
        if(!used)continue;
        ins.push_back(x);
        for(int j:{15,16})for(int y:P.group[202][j]){
            bool set=x==z&&(y==W(15,16)||y==W(16,2)||y==W(16,4));
            assert(entry(x,y)==(set?one:zero));
        }
        Row t=entry(x,W(17,1));
        plus_in(t,entry(x,W(17,2)));
        assert(t==(x==z?one:zero));
        assert(entry(x,W(17,4)).empty());
    }
    ac(ins);
    cout<<"PASS normalization and two eta products on X12[2]"<<endl;
}
