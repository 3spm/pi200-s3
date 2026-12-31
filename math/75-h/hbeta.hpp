#include "sigma_common.hpp"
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
    void test(const Row& v) {
        Poly target=sum(v);
        if(target.empty())return;
        vector<Id> first,second;
        for(auto& [i,r]:c.equations.pivots){
            const Row& m=ring.monomials().at(i);
            if(m.size()==3 && r.size()==11 && aliases.count(m.back()) &&
               aliases.at(m.back())->size()==258) first.push_back(i);
            if(m.size()==2 && r.size()==28 && aliases.count(m.back()) &&
               aliases.at(m.back())->size()==17) second.push_back(i);
        }
        cout<<"Mixed target terms "<<target.size()<<", candidates "
            <<first.size()<<" and "<<second.size()<<endl;
        for(Id i:first)for(Id j:second) {
            Poly p=discrepancy(i),q=discrepancy(j);
            auto n=p.size();add(p,q);
            if(p==target){
                cout<<"PASS Boolean expansion with "<<n<<" and "<<q.size()
                    <<" terms, pivots "<<i<<" and "<<j<<endl;
                return;
            }
        }
        assert(false);
    }
};
}

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto U = [](int n,int s,Id b) {
        int x=cell(n,s,b);
        assert(!P.stable[x]);
        return x;
    };
    auto S = [](int n,int s,Id b) {
        assert(has_single_bit(b));
        int x=P.index(n+4,s+3,P.nn[n+4][s+3]+countr_zero(b));
        assert(P.stable[x]);
        return x;
    };
    auto sphere = [](int n,int s) {
        List r;
        for(int x:P.group[n+4][s+3])if(P.stable[x])r.push_back(x);
        return r;
    };
    int z=U(201,22,2),v=U(201,23,4),w=U(201,23,16);
    List all{z};
    for(int s=23;s<=27;++s)
        for(int x:P.group[201][s])if(!P.stable[x])all.push_back(x);
    for(int s=20;s<=24;++s)
        for(int x:sphere(197,s))all.push_back(x);
    // Start the ordinary input at z. Use no stable input at grade 19.
    for(int y:sphere(196,21)) assert(h(z,y)<=1 && t.entry(z,y)==zero);
    for(int y:sphere(196,22)) if(y!=S(196,22,2)&&y!=S(196,22,8))
        for(int x:all)assert(h(x,y)==0);
    for(Id b:{1,4})for(int x:all)assert(h(x,S(196,23,b))==0);
    cout<<"PASS stable restrictions through grade 23"<<endl;

    int a=U(200,26,4),b=U(200,26,8),d=S(196,24,4),y=S(196,25,2);
    List tests{a,b,d,y};
    direct(all,tests);ac(tests);
    auto active = [&](int x){return x==z||x==v||x==w;};
    for(int x:all)for(int f:tests){
        assert(!h(f,x));
        if(h(x,f))assert(active(x));
    }
    for(int x:all)for(int p:List{z,v,w})assert(!h(x,p));
    for(int x:all){
        assert(t.entry(x,a)==((x==z||x==v)?one:zero));
        assert(t.entry(x,b)==(x==w?one:zero));
        assert(t.entry(x,d)==(x==w?one:zero));
        if(x!=v)assert(t.entry(x,y)==zero);
    }
    assert(h(v,y)==1);
    cout<<"PASS four joint rows"<<endl;
    beta_poly::Check(c).test(t.entry(v,y));
}
