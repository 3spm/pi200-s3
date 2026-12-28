#include "../60-targets15/tests.hpp"

void check(const Computation& c) {
    const Row one{0}, zero{};
    auto Z=[](int s,Id b) {return at(201,s,b);};
    auto ac=[](const vector<int>& v) {
        for(int x:v)for(int y:v)assert(!order.height[x][y]);
    };
    auto coef=[&](int x,int y,int d) {
        Row v;
        if(order.height[x][y]){
            assert(P.gap(x,y)<=max_gap && P.degree(x,y)==d);
            assert(order.height[x][y]==1);
            for(auto& [k,r]:c.operation(x,y))
                if(k==alg.base[d])plus_in(v,c.equations.reduce(r));
        }
        return v;
    };
    // Test a connecting class on the full interval beginning at 30.
    zero_test(c,23,{Y(26,16),Y(26,32),Y(28,8),Y(32,2)});
    for(int t:{30,31})for(int n:{199,200})for(int x:P.group[n][t])
        assert(!order.height[x][Y(32,2)]);
    cout<<"PASS the connecting coordinate at Y32[2] is zero"<<endl;

    // The raw incoming classes used to normalize the connecting symbol.
    image(c,X(28,4),30,16);
    image(c,X(27,2),31,32,8);
    image(c,X(27,64),31,80,8);
    image(c,X(29,1),31,8);
    vector<int> a{Y(30,1),Y(30,2)};
    for(int x:P.group[199][31])a.push_back(x);
    ac(a);
    for(int y:{T(33,16),T(34,32)}) {
        vector<int> used;
        for(int x:a) {
            if(y==T(34,32) && x==Y(31,4))continue;
            bool hit=y==T(33,16) ? x==Y(31,4) :
                         (x==Y(31,16) || x==Y(31,64));
            assert(coef(x,y,0)==(hit?one:zero));
            if(order.height[x][y])used.push_back(x);
        }
        for(int t=32;t<P.cells[y].s;t++)for(int x:P.group[199][t]){
            assert(coef(x,y,0)==zero);
            if(order.height[x][y])used.push_back(x);
        }
        ac(used);
    }
    cout<<"PASS normalized Y31 is supported on 1 and 2"<<endl;

    // Coextension test on the eta cone. Auxiliary top zero away from Z31[4].
    vector<int> inputs{Y(30,1),Y(30,2),Y(31,1),Y(31,2),Z(31,4)};
    ac(inputs);
    for(int x:inputs)for(int u:P.group[199][32])assert(!order.height[x][u]);
    for(int t:{32,33})for(int x:P.group[199][t])inputs.push_back(x);
    for(int t:{31,32,33,34})for(int y:P.group[200][t]){
        if(t==34 && y!=X(34,2))continue;
        vector<int> used;
        for(int x:inputs)if(P.cells[x].s<t){
            bool hit=(y==X(33,32) && (x==Y(31,1) || x==Y(31,2) || x==Z(31,4)))
                   ||(y==X(34,2) && x==Y(32,2));
            assert(coef(x,y,x==Z(31,4)?0:2)==(hit?one:zero));
            if(order.height[x][y])used.push_back(x);
        }
        ac(used);
    }
    assert(!order.height[X(33,32)][X(34,2)]);
    cout<<"PASS eta product through 33 and terminal bit X34[2]"<<endl;

    // From grade 27, every earlier coordinate relevant at X34[2]
    // is zero by one preceding test.
    vector<int> out{X(30,64),X(31,2),X(32,1),X(34,2)}, late;
    vector<int> pivots{Z(28,8),Z(29,1),Z(30,1)};
    ac(out);
    for(int t=27;t<34;t++)for(int x:P.group[201][t]){
        if(t==27 && x!=Z(27,2))continue;
        bool used=false;
        for(int i=0;i<4;i++){
            if(t>=P.cells[out[i]].s)continue;
            if(order.height[x][out[i]])used=true;
            if(i==3 && find(pivots.begin(),pivots.end(),x)!=pivots.end()){
                assert(order.height[x][out[i]]<=1);
                continue;
            }
            bool hit=i<3 && x==pivots[i];
            assert(coef(x,out[i],0)==(hit?one:zero));
        }
        if(used)late.push_back(x);
    }
    ac(late);
    cout<<"PASS no additional boundary at X34 from grade 27 onward"<<endl;
}
