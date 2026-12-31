#include "../66-hidden19/sigma_common.hpp"

namespace chi_zero {
void run(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto X=[](int s, Id i){return cell(200,s,i);};
    auto Z=[](int s, Id i){return cell(201,s,i);};
    const int a=Z(23,32), b=Z(27,4), f=Z(26,2), d=Z(28,8), e=Z(29,1);

    // Construct one lift in the upward closure, including every obstruction to 31.
    List A{a,b,f,d,e}, B;
    ac(A);
    append(B,200,24,31);
    direct(A,B);
    for(int x:A)for(int s:{24,25})for(int z:P.group[201][s])assert(!h(x,z));
    const Row t=m.entry(a,X(29,16)), v=m.entry(a,X(30,64));
    for(int s=24;s<=31;++s) {
        m.column(b,200,s,s==30 ? 32 : 0);
        m.column(f,200,s,s==29 ? 16 : 0);
        m.column(d,200,s,s==30 ? 64 : 0);
        m.column(e,200,s,s==31 ? 6 : 0);
    }
    const int u=X(34,2);
    auto vanish=[&](int y){
        Row r=m.entry(a,y);
        plus_in(r,m.entry(b,y));
        plus_in(r,m.entry(e,y));
        Row p=m.entry(f,y), q=m.entry(d,y);
        if(q==one) plus_in(r,v);
        else assert(q.empty());
        if(y!=u) {
            if(p==one) plus_in(r,t);
            else assert(p.empty());
            assert(r.empty());
        } else {
            // The one remaining monomial abbreviates p*t, exactly.
            assert(q==one && r.size()==1 && p.size()>1 && t.size()>1);
            Row factors{ring.aliases.at(p),ring.aliases.at(t)};
            sort(factors.begin(),factors.end());
            assert(factors==ring.monomials().at(r[0]));
        }
    };
    for(int y:B) vanish(y);

    // The common projection also controls all corrections at grades 26 and up.
    List I{a}, T{X(28,2),X(29,8),X(29,16),X(30,16),X(30,32),
                 X(30,64),X(31,2),X(32,1),X(32,4),u};
    append(I,201,26,33);
    direct(I,T);
    ac(T);
    for(int y:T) vanish(y);
    const List pivots{Z(26,1),Z(27,1),f,Z(27,8),b,d,e,Z(30,1)};
    for(int x:I) if(x!=a) {
        auto it=find(pivots.begin(),pivots.end(),x);
        if(it==pivots.end()) {
            for(int y:T) assert(m.entry(x,y).empty());
        } else {
            size_t i=it-pivots.begin();
            for(size_t j=0;j<=i;++j) assert(m.entry(x,T[j])==(i==j ? one : zero));
        }
    }
    assert(m.entry(pivots.back(),T[8])==one);
    cout<<"PASS Z23[32] through grade 34, chi=0"<<endl;
}
}
#include "xi19.hpp"
#include "h30invol.hpp"
#include "h30xi.hpp"
void check(const Computation& c) { chi_zero::run(c); check_xi(c); h30invol::run(c); h30xi::run(c); }
