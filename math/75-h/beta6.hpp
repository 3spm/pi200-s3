// Include after a32eta20.hpp. All entries in the final common placement.
namespace beta6 {
using namespace eta20;
using Cells=vector<int>;
void run(const Computation& c) {
    auto id=[](int n,int s,Id b){
        assert(has_single_bit(b));
        return P.index(n,s,countr_zero(b));
    };
    auto X=[&](int s,Id b){return id(200,s,b);};
    auto Y=[&](int s,Id b){return id(199,s,b);};
    auto D=[&](int s,Id b){return id(198,s,b);};
    auto h=[](int x,int y){return order.height[x][y];};
    Expand e(c);
    auto entry=[&](int x,int y){
        assert(h(x,y)<=1);
        if(!h(x,y))return Poly{};
        int d=P.degree(x,y);
        assert(0<=d&&d<=2);
        auto& p=c.operation(x,y);
        if(p.empty())return Poly{};
        assert(p.size()==1&&p.front().first==alg.base[d]);
        return e.row(c.equations.reduce(p.front().second));
    };
    auto block=[](int n,int a,int b){
        Cells x;
        for(int s=a;s<=b;++s)for(int i:P.group[n][s])x.push_back(i);
        return x;
    };
    auto direct=[&](Cells x,Cells y){
        for(int i:x)for(int j:x)assert(!h(i,j));
        for(int i:y)for(int j:y)assert(!h(i,j));
        for(int i:x)for(int j:y)assert(!h(j,i)&&h(i,j)<=1);
    };
    int x=Y(21,2),y=Y(22,4),z=Y(23,1);
    Cells I={x,y,z},O;
    for(int j:block(198,22,27))if(h(x,j)||h(y,j)||h(z,j))O.push_back(j);
    direct(I,O);
    Poly beta=entry(id(195,20,1),id(194,28,8));
    Poly q=entry(x,D(26,8));
    for(int j:block(198,22,27)){
        assert(entry(y,j)==(j==D(26,8)?one:Poly{}));
        assert(entry(x,j)+q*entry(y,j)+entry(z,j)==(j==D(27,2)?beta:Poly{}));
    }
    for(int i:block(199,21,26))if(i!=x)assert(!h(i,D(27,2)));
    cout<<"PASS beta equals the sixth obstruction, no shorter incoming to its bit"<<endl;
    for(int i:block(199,21,21))for(int j:block(200,22,22))
        assert(entry(i,j)==(i==x&&j==X(22,8)?one:Poly{}));
    for(int i:block(200,19,19))for(int j:block(199,21,21))
        assert(entry(i,j)==((i==X(19,1)&&j==Y(21,4))||(i==X(19,2)&&j==Y(21,8))?one:Poly{}));
    for(int j:block(199,20,21))assert(entry(X(18,1),j)==(j==Y(21,1)?one:Poly{}));
    for(int i:block(198,27,27))for(int j:block(197,29,29))
        assert(entry(i,j)==(i==D(27,4)&&j==id(197,29,2)?one:Poly{}));
    for(int i:block(199,24,25))for(int j:block(198,26,27))
        assert(entry(i,j)==(i==Y(24,1)&&j==D(27,1)?one:Poly{}));
    cout<<"PASS eta column at 21 and the second and third arrivals at both endpoints"<<endl;
}
}
