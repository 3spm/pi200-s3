#include "../54-grade23/nu32.hpp"
#include "../54-grade23/nu6.hpp"

void check(const Computation& c){
    check_nu32(c);
    check_nu6(c);
    auto u=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto X=[&](int s,Id b){return u(200,s,b);};
    auto Y=[&](int s,Id b){return u(199,s,b);};
    auto Z=[&](int s,Id b){return u(201,s,b);};
    auto W=[&](int s,Id b){return u(202,s,b);};
    auto h=[](int x,int y){return order.height[x][y];};
    const Row one{0},zero{};
    // The degree-three operation on the cone of the coextension reads
    // xi_2. Every other test here reads the first Milnor coordinate.
    auto entry=[&](int x,int y){
        Row r;
        if(!h(x,y))return r;
        int d=P.degree(x,y);
        assert(h(x,y)==1 && d>=0 && d<=c.stored_width(P.gap(x,y)));
        for(auto &[i,a]:c.operation(x,y))
            if(i==alg.base[d]+(d==3))plus_in(r,c.equations.reduce(a));
        return r;
    };
    const int a=X(13,32),b=Z(14,8),u4=X(15,4),p=Z(15,1);
    // The ordinary class on these two units lifts through 17.
    for(int s=14;s<=17;s++)for(int y:P.group[199][s])
        for(int x:{a,X(15,64)})assert(entry(x,y)==(y==Y(17,8)?one:zero));
    for(int s:{14,15})for(int y:P.group[200][s])assert(!h(a,y)&&!h(b,y));
    assert(!h(a,b) && !h(a,p) && !h(b,p));
    // No earlier correction reaches the tested top choice in degree 201.
    for(int n:{200,201})for(int x:P.group[n][14])assert(!h(x,p));
    auto inputs=[&](int top,int s){
        vector<int> in{a};
        if(top>=201 && s>=14)in.push_back(b);
        for(int n:{200,201,203})if(n<=top)
            for(int j=15;j<=s;j++)for(int x:P.group[n][j])
                if(n!=201 || j>15 || x==p)in.push_back(x);
        return in;
    };
    // Each output is tested independently.
    for(int s=14;s<=17;s++)for(int y:P.group[200][s]){
        for(int x:inputs(201,s-1)){
            bool nonzero=(y==X(17,2) || y==X(17,8))&&(x==b || x==u4 || x==p);
            if(y==X(17,4))nonzero=x==a || x==b;
            if(y==X(17,64))nonzero=x==b || x==X(15,1) || x==X(15,64);
            assert(entry(x,y)==(nonzero?one:zero));
        }
    }
    for(int x:inputs(200,16))
        assert(entry(x,Y(17,8))==((x==a || x==X(15,1)||x==X(15,64))?one:zero));
    cout<<"PASS prescribed Moore extension through 17"<<endl;
    for(int s=14;s<=17;s++)for(int y:P.group[202][s]){
        if(s==16 && y!=W(16,1) && y!=W(16,8))continue;
        if(s==17 && y!=W(17,1))continue;
        for(int x:inputs(203,s-1)){
            bool nonzero=(y==W(15,32) && x==b) ||
                (y==W(16,8) && (x==u4 || x==p));
            assert(entry(x,y)==(nonzero?one:zero));
        }
        if(s>=16)for(int t=15;t<s;t++)for(int z:P.group[202][t])assert(!h(z,y));
    }
    cout<<"PASS coextension through W17[1]"<<endl;
    Row nu32,nu6;
    for(int x:{Y(14,32),Y(15,4),Y(16,64)})plus_in(nu32,entry(x,W(17,1)));
    for(int x:{Y(15,1),Y(16,32),Y(16,64)})plus_in(nu6,entry(x,W(17,1)));
    Row r=entry(W(13,1),W(15,32));
    assert(nu6==r);
    plus_in(nu32,r);
    assert(nu32==one);
    // The double Moore test at 191 of section 60-grade18.
    const int out=u(191,17,4);
    for(int t:{15,16})for(int n:{190,191})for(int y:P.group[n][t])
        assert(!h(u(191,14,1),y));
    for(int t:{15,16})for(int n:{190,191,192})for(int x:P.group[n][t])
        assert(!h(x,out));
    Row same=entry(u(190,14,1),out);
    plus_in(same,entry(u(191,14,1),out));
    assert(same==r);
    for(int i:{2,4})assert(entry(u(191,14,i),out).empty());
    // The two products start with zero auxiliary input in stem 203.
    for(int s:{15,16})for(int x:P.group[203][s])assert(entry(x,W(17,1)).empty());
    for(int x:P.group[202][16])
        assert(entry(x,Z(18,64))==(P.cells[x].i<3?one:zero));
    cout<<"PASS individual first coordinates of both nu products"<<endl;
    assert(entry(W(17,1),Z(21,2))==one);
    for(int s=17;s<=20;s++)for(int x:P.group[202][s])if(x!=W(17,1))assert(!h(x,Z(21,2)));
    cout<<"PASS last test at Z21[2]"<<endl;
}
