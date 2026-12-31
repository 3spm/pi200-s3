// Check an involution of the Boolean system in this run.
#include <set>
#define check check_ninth
#include "ninth_four.hpp"
#undef check
namespace ninth_symmetry {
using Poly = set<Row>;
const Poly one{Row{}};
void add(Poly& p,const Poly& q){
    for (const Row& u:q)
        if (!p.erase(u)) p.insert(u);
}
Poly multiply(const Poly& p,const Poly& q){
    Poly h;
    for (const auto& u:p) for (const auto& v:q){
        Row r;
        set_union(u.begin(),u.end(),v.begin(),v.end(),back_inserter(r));
        if(!h.erase(r))h.insert(r);
    }
    return h;
}
void test(const Computation& c){
    auto cell=[](int n,int s,Id b){
        assert(has_single_bit(b));
        return P.index(n,s,countr_zero(b));
    };
    auto entry=[&](int x,int y,int k=0){
        Row out;
        for(auto& [j,v]:c.operation(x,y))
            if(j==alg.base[P.degree(x,y)]+k)plus_in(out,c.equations.reduce(v));
        return out;
    };
    Row w=entry(cell(188,27,4),cell(187,30,1));
    Row alpha=entry(cell(195,33,2),cell(194,36,1));
    Row complement=entry(cell(196,23,1),cell(195,28,4));
    plus_in(complement,Row{0});
    assert(w.size()==1 && alpha.size()==1 && complement.size()<=1);

    // Free coordinates, named by their signed row labels.
    Id size=ring.monomials().size();
    set<Id> flip;
    auto mark=[&](int n,int s,Id i,int m,int t,Id j,int k){
        int x=cell(n,s,i),y=cell(m,t,j);
        Id z=ring.variable(100+(t-s)*max_gap,P.local(x,y,k));
        assert(z<size && !c.equations.pivots.count(z));
        assert(flip.insert(z).second);
    };
#ifdef WIDE_NINTH
    mark(194,24,1,200,28,1,0);
    mark(194,24,1,203,28,1,4);
    mark(191,23,1,195,28,1,1);
    mark(194,24,1,194,30,32,0);
    mark(190,23,1,192,29,1,0);
    mark(197,25,8,199,31,4,1);
    mark(196,25,2,195,33,16,0);
    mark(197,27,8,196,35,4,0);
#else
    mark(194,24,1,200,28,1,0);
    mark(191,23,1,195,28,1,1);
    mark(194,24,1,200,29,1,0);
    mark(194,24,1,200,29,1,1);
    mark(194,24,1,194,30,4,0);
    mark(194,24,1,194,30,32,0);
    mark(190,22,8,195,28,1,1);
    mark(196,25,2,195,33,16,0);
    mark(197,27,8,196,35,4,0);
#endif
    unordered_map<Id,Poly> changes;
    unordered_map<Id,const Row*> aliases;
    for(auto& [row,i]:ring.aliases)aliases[i]=&row;
    auto delta=[&](const Row& row,Id end){
        Poly q;
        for (Id j:row)if(j!=end){
            assert(j<end);
            if(changes.count(j))add(q,changes.at(j));
        }
        return q;
    };
    auto before=[&](Id j){
        if(!j || j==w[0] || j==alpha[0])return one;
        if(!complement.empty() && j==complement[0])return Poly{};
        return Poly{Row{j}};
    };
    for(Id i=1;i<size;++i){
        const auto& mon=ring.monomials()[i];
        bool defined=aliases.count(i) || mon.size()>1;
        bool pivot=c.equations.pivots.count(i);
        Poly q;
        if(aliases.count(i))q=delta(*aliases.at(i),i);
        else if(mon.size()>1 && any_of(mon.begin(),mon.end(),
                    [&](Id j){return changes.count(j);})){
            Poly p=one,r=one;
            for(Id j:mon){
                assert(j<i);
                Poly v=before(j);
                p=multiply(p,v);
                if(changes.count(j))add(v,changes.at(j));
                r=multiply(r,v);
            }
            add(p,r);q=std::move(p);
        }
        if(pivot){
            const Row& row=c.equations.pivots.at(i);
            assert(row.back()==i);
            Poly v=delta(row,i);
            if(defined)assert(v==q);
            q=std::move(v);
        }
        if(flip.count(i)){
            assert(!defined && !pivot);
            q=one;
        }
        if(!q.empty())changes[i]=std::move(q);
    }
    auto change=[&](const Row& row){return delta(row,size);};
    for(const Row& r:{w,alpha,complement})assert(change(r).empty());
    int U=cell(194,24,1), L=cell(194,30,4);
    assert(change(entry(U,L))==one);
    assert(change(entry(cell(195,25,2),L)).empty());
    assert(change(entry(cell(200,25,4),cell(200,29,2))).empty());
    assert(change(entry(U,cell(200,28,1)))==one);
    Row ell;
    for(int y:{cell(201,31,8),cell(201,32,1),cell(201,32,4),cell(201,33,2)})
        plus_in(ell,entry(cell(202,26,4),y));
    assert(change(ell).empty());
    cout<<"PASS exact symmetry with "<<flip.size()<<" free shifts and "
        <<changes.size()<<" changed ring labels"<<endl;
}
}
void check(const Computation& c){
    ninth_symmetry::test(c);
    check_ninth(c);
}
