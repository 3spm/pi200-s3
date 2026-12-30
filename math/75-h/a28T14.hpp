#include "a28t12.hpp"
#include "a28double13.hpp"
#include "a28value13.hpp"

// Direct ordinary calculations in stem 198. All endpoints are inclusive.
void lift14(const Computation& c) {
    using V = vector<int>;
    const Row zero{}, one{0};
    auto T=[](int s,Id m){return P.index(198,s,countr_zero(m));};
    auto Q=[](int s,Id m){return P.index(197,s,countr_zero(m));};
    auto h=[](int x,int y){return order.height[x][y];};
    auto in=[](const V& v,int x){return find(v.begin(),v.end(),x)!=v.end();};
    auto outputs=[](int s,int t){
        V v;
        for(int j=s;j<=t;++j)for(int y:P.group[197][j])v.push_back(y);
        return v;
    };
    // Restrict to the upward closure of roots, then to the downward
    // closure of the selected tests in it. Check every T correction.
    auto project=[&](const V& roots,const V& tests){
        for(int x:roots)for(int z:roots)assert(!h(x,z));
        V reached;
        for(int y:tests) {
            bool hit=false;
            for(int x:roots) {
                assert(P.gap(x,y)<=max_gap);
                assert(h(x,y)<=1);
                if(h(x,y))hit=true;
            }
            if(hit)reached.push_back(y);
        }
        for(int y:reached) {
            for(int z:reached)assert(!h(y,z));
            for(int x:roots)assert(!h(y,x));
        }
        for(int s=14;s<=21;++s)for(int z:P.group[198][s])
            if(!in(roots,z))
                for(int x:roots)if(h(x,z))
                    for(int y:tests)assert(!h(z,y));
    };
    auto D=[&](int x,int y){
        int g=P.gap(x,y);
        assert(P.degree(x,y)==0 && g<=max_gap && h(x,y)<=1);
        if(!h(x,y))return zero;
        assert(g>0 && c.stored_width(g)>=0);
        return c.scalar(x,y);
    };
    auto row=[&](int x,V tests){
        Row r;
        for(int y:tests)plus_in(r,D(x,y));
        return r;
    };
    assert(P.group[197][20].size()==4);
    assert(P.group[197][21].size()==1);
    assert(P.group[197][22].size()==2);
    V roots{T(14,4),T(16,2),T(16,256),T(16,16),T(17,1),
            T(17,2),T(15,4),T(16,1024)};
    V pivots{Q(18,4),Q(18,16),Q(19,2),Q(19,8),Q(19,4)};
    V tests=outputs(15,19);
    for(int m:{1,2,4})tests.push_back(Q(20,m));
    tests.push_back(Q(22,1));
    project(roots,tests);
    for(size_t j=0;j<pivots.size();++j)
        for(size_t k=j;k<pivots.size();++k)
            assert(D(roots[k+1],pivots[j])==(k==j?one:zero));
    auto check_row=[&](int x){
        for(int y:tests)
            if(!in(pivots,y) && y!=Q(18,8) && y!=Q(20,2)
               && y!=Q(20,4) && y!=Q(22,1))assert(D(x,y)==zero);
        assert(row(x,{Q(18,4),Q(18,8)})==zero);
        assert(row(x,{Q(18,16),Q(20,2)})==zero);
        assert(row(x,{Q(18,16),Q(20,4)})==zero);
        assert(row(x,{Q(18,4),Q(19,2),Q(19,4),Q(22,1)})==zero);
    };
    for(int x:roots)check_row(x);
    cout<<"PASS five pivots and the test at Q22[1] in the common closure"<<endl;

    V pair{T(15,4),T(17,2)}, early=outputs(16,20);
    project(pair,early);
    for(int x:pair) {
        for(int y:early)if(y!=Q(19,4) && y!=Q(20,8))assert(D(x,y)==zero);
        assert(row(x,{Q(19,4),Q(20,8)})==(x==pair.front()?one:zero));
    }
    for(auto [x,t,y]:vector<array<int,3>>{
        {T(16,1024),21,Q(21,1)}, {T(19,2),22,Q(22,2)}}) {
        V v=outputs(P.cells[x].s+1,t);
        project({x},v);
        for(int z:v)assert(D(x,z)==(z==y?one:zero));
    }
    cout<<"PASS remaining corrections at Q20[8], Q21[1] and Q22[2]"<<endl;

    // The same projection works in the enlarged upward closure.
    for(int m:{8,32}) {
        int x=T(14,m);
        roots.push_back(x);
        project(roots,tests);
        check_row(x);
        cout<<"PASS additional input T14["<<m<<"]"<<endl;
    }
}

void check(const Computation& c) {
    lift12(c);
    lift14(c);
    double13(c);
    trans13::run(c);
}
