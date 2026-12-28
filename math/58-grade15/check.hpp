#include "kernel.hpp"

// In both double Moore calculations the cell order is bottom, two
// middles, top. All mask arguments to unit() are single powers of two.
void check(const Computation& c) {
    check_grade15(c);
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto row=[&](int x,int y) {
        int d=P.degree(x,y);
        assert(0<=d && d<=2 && order.height[x][y]<=1);
        Row a;
        for(auto& [k,r]:c.operation(x,y)) {
            assert(k==alg.base[d]);
            plus_in(a,c.equations.reduce(r));
        }
        return a;
    };
    auto bit=[](int i){return 1u<<P.cells[i].i;};
    auto sum=[](Row a,const Row& b){plus_in(a,b);return a;};
    const Row zero{},one{0};
    int bottom=unit(190,18,8), a=unit(192,18,8), b=unit(192,18,16);
    auto top=[&](int x){return sum(row(x,a),row(x,b));};
    Row w;
    // The two second columns on the Moore input cancel. The same
    // checks apply to a middle cell of the smash.
    for(int i:{1,4,8,16}) {
        int x=unit(192,15,i);
        for(int n:{191,192})for(int s:{16,17})for(int y:P.group[n][s]){
            if(s==16)assert(!order.height[x][y]);
            bool hit=(n==191 ? (i==1||i==8)&&bit(y)==16
                         : bit(y)==2 || (bit(y)==4&&(i==4||i==8)));
            assert(row(x,y)==(hit && s==17 ? one : zero));
        }
        assert(!order.height[x][unit(191,18,1)]);
        plus_in(w,top(x));
    }
    // The exception to the primary comparison on the source output
    // has no scalar predecessor. The other outputs share one set of
    // corrections for all three coordinates in the target test.
    for(int s:{16,17})for(int n:{191,192,193})for(int x:P.group[n][s]){
        if(n==192)assert(!order.height[x][unit(191,18,1)]);
        if(order.height[x][a]||order.height[x][b]||order.height[x][bottom]){
            assert(s==16);
            for(int i:{1,4,8,16})assert(!order.height[unit(192,15,i)][x]);
        }
        Row r=top(x);
        if(n==191)plus_in(r,row(x,bottom));
        assert(r.empty());
    }
    cout<<"PASS first double Moore test, including the shared corrections"<<endl;

    int out=unit(193,17,1);
    Row v;
    for(int x:{unit(192,14,2),unit(193,14,4),unit(193,14,1),unit(194,14,1)}) {
        int n=P.cells[x].n;
        for(int s:{15,16})for(int m=n-1;m<=193;m++)
            for(int y:P.group[m][s])assert(!order.height[x][y]);
        plus_in(v,row(x,out));
    }
    for(int s:{15,16})for(int n:{192,193,194})for(int x:P.group[n][s])
        assert(!order.height[x][out]);
    cout<<"PASS second double Moore test with no later corrections"<<endl;

    int y=unit(200,18,8);
    auto h=[&](int i){return row(unit(200,15,i),y);};
    auto d=[&](int i){return row(unit(201,15,i),y);};
    Row p=c.equations.reduce({ring.variable(30,2409)});
    Row known=c.equations.reduce({ring.variable(30,1011),ring.variable(30,1012)});
    assert(d(2)==p && h(8)==p);
    assert(sum(h(1),w)==known && h(64)==zero);
    assert(h(2)==v);
    assert(sum(h(4),d(1))==sum(w,p));
    cout<<"PASS doubling on the seven third cycles at grade 15"<<endl;
}
