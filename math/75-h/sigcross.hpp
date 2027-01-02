#include "sigma_common.hpp"
#include "lowcs.hpp"
namespace sigcross {
using namespace sigma;
#include "cross_terms.hpp"
Row cross(const Computation& c,int x,int y){
    if(!h(x,y))return {};
    MatrixTest m{c};
    assert(P.degree(x,y)==8 && h(x,y)<=2);
    Row r=m.entry(x,y);
    if(h(x,y)==1)return r;
    for(int z=0;z<(int)P.cells.size();++z)if(h(x,z)&&h(z,y)){
        int a=P.degree(x,z),b=P.degree(z,y);
        assert(a+b==9 && h(x,z)==1 && h(z,y)==1);
        if(!b){
            // The top auxiliary also contributes as a free scalar input.
            assert(P.cells[z].n==201);
            for(int j=0;j<alg.count[a];++j)assert(m.entry(x,z,j).empty());
            continue;
        }
        assert(a>0 && b>0);
        if(a==8)assert(m.entry(x,z).empty());
        if(b==8)assert(m.entry(z,y).empty());
        for(auto [d,i,e,j]:cross_terms)if(d==b && e==a){
            Row u=m.entry(z,y,i),v=m.entry(x,z,j);
            if(u.empty()||v.empty())continue;
            assert(u==one||v==one);
            plus_in(r,u==one?v:u);
        }
    }
    return r;
}
void test(const Computation& c){
    MatrixTest m{c};
    auto B=[](int s,Id i=1){return cell(193,s,i);};
    auto X=[](int s,Id i=1){return cell(200,s,i);};
    auto Z=[](int s,Id i=1){return cell(201,s,i);};
    List I{B(26,2),B(27,2),B(27,4)};
    append(I,193,28,31);
    I.erase(find(I.begin(),I.end(),B(28)));
    append(I,201,26,31);
    List O{X(28,2),X(29,8),X(30,4),X(30,16),X(30,64),
           X(31,1),X(31,2),X(32,1),X(32,4)};
    ac(O);
    for(int x:I)for(int y:O)if(h(x,y)){
        for(int z:O)assert(!h(z,x));
        for(int i:I)if(h(i,x)){
            assert(P.cells[i].n==193 && P.cells[x].n==201);
            assert(h(i,x)==1);
            for(int j=0;j<alg.count[9];++j)assert(m.entry(i,x,j).empty());
        }
        if(P.cells[x].n==201)assert(h(x,y)==1);
        else assert(h(x,y)<=2);
    }
    auto op=[&](int x,int y){
        return P.cells[x].n==201 ? m.entry(x,y) : cross(c,x,y);
    };
    for(int x:I){
        assert(op(x,O[0])==(x==Z(26)?one:zero));
        assert(op(x,O[1])==(x==Z(27)?one:zero));
        if(x==Z(26)||x==Z(27))continue;
        assert(op(x,O[2]).empty());
        assert(op(x,O[3])==(x==Z(27,8)?one:zero));
        if(x==Z(27,8))continue;
        Row r;
        for(int j=4;j<=8;++j)plus_in(r,op(x,O[j]));
        assert(r.empty());
    }
    cout<<"PASS signed correction and joint test through X32"<<endl;
}
}
#include "eta-in.hpp"
#include "nuseed.hpp"
#include "nurows.hpp"
#include "eta-global.hpp"
#include "n21-in.hpp"
#include "n21-out.hpp"
#include "n19-in.hpp"
void check(const Computation& c){
    lowcs(c);
    sigcross::test(c);
    eta_in(c);
    nuseed::test(c);
    nurows::test(c);
    eta_global(c);
    n21_in(c);
    n21_out(c);
    n19_in(c);
}
