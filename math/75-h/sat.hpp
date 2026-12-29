#include "../44-doubling/late.hpp"

// Double a raw lift of Z19[2] through 25. Use one signed diagram for
// the constraints on its corrections and its Moore extension.
void check(const Computation& c) {
    check_late(c);
    auto unit=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto X=[&](int s,Id b){return unit(200,s,b);};
    auto Z=[&](int s,Id b){return unit(201,s,b);};
    auto W=[&](int s,Id b){return unit(202,s,b);};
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
    const Row one{0};
    vector<int> S{Z(19,2)}, T{X(23,2),X(23,16),X(25,1),X(25,4)};
    for(int i=20;i<=24;i++)for(int x:P.group[201][i])S.push_back(x);
    vector<int> top{W(19,16),W(20,1)}, src, out;
    auto retain=[&](int x,int y){
        if(order.height[x][y]){
            src.push_back(x);
            out.push_back(y);
            assert(order.height[x][y]==1);
        }
    };
    for(int x:S)for(int y:T)retain(x,y);
    vector<int> all=S;
    all.insert(all.end(),top.begin(),top.end());
    for(int x:all){
        for(int w:top)assert(!order.height[x][w]);
        for(int i=20;i<=23;i++)for(int y:P.group[201][i])retain(x,y);
    }
    ac(src);
    ac(out);

    // The four rows in check_late force u1=u4 and u8=u16=0.
    // The initial Z input and both W inputs cancel through 22.
    for(int i=20;i<=23;i++)for(int y:P.group[201][i]){
        if(y==Z(23,8))continue;
        Row r=entry(Z(19,2),y);
        for(int w:top)plus_in(r,entry(w,y));
        assert(r==(y==Z(23,32)?one:Row{}));
        assert(entry(Z(20,1),y)==entry(Z(20,4),y));
        for(int x:S){
            if(x==Z(19,2)||x==Z(20,1)||x==Z(20,4)||
               x==Z(20,8)||x==Z(20,16))continue;
            assert(entry(x,y).empty());
        }
    }
    cout<<"PASS 2Z19[2] through 23 has symbol 32 modulo 8 for every lift through 25"<<endl;

    // The earlier obstruction groups. Test Z20[2] with no top inputs
    // through 23. The previous antichain calculation includes these rows.
    for(int i=21;i<=23;i++)for(int y:P.group[201][i]){
        assert(entry(Z(20,2),y)==(y==Z(23,8)?one:Row{}));
        for(int j=21;j<i;j++)for(int x:P.group[201][j])assert(entry(x,y).empty());
    }
    src.clear();
    out.clear();
    vector<int> early{W(17,1),W(19,16),W(20,1)};
    vector<int> ins=early;
    for(int i=20;i<=21;i++)for(int x:P.group[201][i])ins.push_back(x);
    for(int x:ins){
        for(int w:early)assert(!order.height[x][w]);
        for(int i=18;i<=22;i++)for(int y:P.group[201][i])retain(x,y);
    }
    ac(src);
    ac(out);
    const Row k=entry(W(17,1),Z(22,2));
    for(int i=18;i<=22;i++)for(int y:P.group[201][i]){
        bool ten=y==Z(22,2)||y==Z(22,8);
        Row line=y==Z(21,2)?one:Row{};
        if(ten)plus_in(line,k);
        assert(entry(W(17,1),y)==line);
        assert(entry(W(20,1),y)==(ten?one:Row{}));
        assert(entry(W(19,16),y)==(y==Z(22,16)?one:Row{}));
        for(int x:P.group[201][21])assert(entry(x,y).empty());
        for(int x:P.group[201][20]){
            bool hit=((x==Z(20,1)||x==Z(20,4))&&
                      (y==Z(22,8)||y==Z(22,16)))||
                     (x==Z(20,16)&&y==Z(21,2));
            assert(entry(x,y)==(hit?one:Row{}));
        }
    }
    cout<<"PASS Z20 doubles through 22 and 2Z20[2] = Z23[8] through 23"<<endl;
}
