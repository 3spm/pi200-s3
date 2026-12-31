#define FZ_LONG
#include "fz20.hpp"
#include <set>
namespace beta_poly {
using Poly=set<Row>;
const Poly one{Row{}};
void add(Poly &a,const Poly &b){
    for(auto& x:b)if(!a.erase(x))a.insert(x);
}
Poly mul(const Poly &a,const Poly &b){
    Poly c;
    for(auto& x:a)for(auto& y:b){
        Row r;
        set_union(x.begin(),x.end(),y.begin(),y.end(),back_inserter(r));
        if(!c.erase(r))c.insert(r);
    }
    return c;
}
struct Check {
    const Computation& c;
    map<Id,const Row*> aliases;
    map<Id,Poly> memo;
    Check(const Computation& c):c(c) {
        for(auto& [r,i]:ring.aliases)aliases.emplace(i,&r);
    }
    Poly sum(const Row& r,Id limit=cutoff) {
        Poly q;
        for(Id j:r){
            if(j==limit)continue;
            assert(j<limit);add(q,expand(j));
        }
        return q;
    }
    Poly defined(Id i) {
        if(!i)return one;
        if(aliases.count(i))return sum(*aliases.at(i),i);
        const Row& r=ring.monomials().at(i);
        if(r.size()==1){assert(r.front()==i);return Poly{Row{i}};}
        assert(r.size()>1);
        Poly q=one;
        for(Id j:r){assert(j<i);q=mul(q,expand(j));}
        return q;
    }
    const Poly& expand(Id i) {
        if(memo.count(i))return memo.at(i);
        auto it=c.equations.pivots.find(i);
        if(it==c.equations.pivots.end())return memo.emplace(i,defined(i)).first->second;
        assert(it->second.back()==i);
        return memo.emplace(i,sum(it->second,i)).first->second;
    }
    Poly discrepancy(Id i) {
        assert(c.equations.pivots.count(i) && ring.monomials().at(i).size()>1);
        Poly p=expand(i);add(p,defined(i));return p;
    }
};
}
#include "fz23.hpp"
void check(const Computation &c){
    fz::initial(c,false);
    using namespace fz;
    using namespace beta_poly;
    MatrixTest t{c};
    Check e(c);
    for(int k:{V(17,1),V(17,2)}){
        for(int n:{200,202})for(int x:block(n,18,18,false))assert(!h(x,k));
        for(int x:block(200,19,19,true))assert(!h(x,k));
    }
    cout<<"PASS terminal cone tests on V17 bits 1 and 2"<<endl;
    for(int x:{V(17,4),V(17,8),V(17,16),V(17,32)}){
        for(int k:block(200,21,24,true))assert(!h(x,k)||k==U(19,64));
        for(int k:block(201,21,22,true))assert(!h(x,k));
    }
    int q=st(193,19,1), z=U(20,8), y=U(21,16), v=V(18,1);
    List I{Z(19,8),Z(19,16),q},O{X(23,2),X(23,16),U(21,1),U(21,4),y};
    List excl{V(17,1),V(17,2),V(18,4),V(18,8),V(19,8)};
    insert(I,block(201,20,23,false));
    for(int x:block(201,20,23,true))if(find(excl.begin(),excl.end(),x)==excl.end())I.push_back(x);
    insert(O,block(200,21,23,true));
    for(int x:block(197,23,23,true))for(int k:O)assert(!h(x,k));
    for(int x:I)for(int k:excl)assert(!h(x,k));
    List A,B;
    for(int x:I)for(int k:O){
        if(h(x,k)){
            assert(h(x,k)==(x==q&&k==y?2:1));
            A.push_back(x);B.push_back(k);
        }
    }
    ac(A);
    for(int i:B)for(int j:A)assert(!h(i,j));
    for(int i:B)for(int j:B)if(h(i,j))assert(i==z&&j==y);
    for(int i=0;i<int(P.cells.size());++i)if(h(q,i)&&h(i,y))assert(i==z);
    assert(h(q,z)==1&&h(z,y)==1&&t.entry(q,z,1)==sigma::one&&t.entry(z,y)==sigma::one);
    for(int x:I)if(x!=q)assert(!h(x,z));
    for(int k:O)if(P.cells[k].s<=23){
        assert(t.entry(q,k)==(k==U(20,2)||k==U(20,16)?sigma::one:zero));
        assert(t.entry(v,k)==(k==U(20,16)?sigma::one:zero));
    }
    auto get=[&](int x,int k){return e.sum(t.entry(x,k));};
    auto a=get(v,y);
    auto b=get(Z(20,1),y);
    add(b,get(Z(20,1),U(20,2)));add(b,mul(a,get(Z(20,1),U(20,16))));
    auto d=get(Z(20,16),y);
    add(d,get(Z(20,16),U(20,2)));add(d,mul(a,get(Z(20,16),U(20,16))));
    add(b,d);
    for(int x:I){
        assert(get(x,U(21,1))==get(x,X(23,2)));
        auto l=get(x,U(21,4));add(l,get(x,U(20,16)));assert(l==get(x,X(23,2)));
        auto p=get(x,y);
        add(p,get(x,U(20,2)));add(p,mul(a,get(x,U(20,16))));
        add(p,mul(b,get(x,X(23,2))));add(p,mul(d,get(x,U(19,16))));
        assert(p.empty());
    }
    cout<<"PASS stable comparison through 21, coefficient sizes "<<a.size()<<" "<<b.size()<<" "<<d.size()<<endl;
    fz::late(c,e);
}
