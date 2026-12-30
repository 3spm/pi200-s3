#include "../66-hidden19/sigma_common.hpp"
namespace trans19 {
using namespace sigma;
using Poly=Rows;
// Boolean polynomials over F_2, each monomial represented by the set
// of its variables. The empty set is 1. Equal monomials cancel in pairs.
void clean(Poly& p){
    sort(p.begin(),p.end());
    size_t k=0;
    for(size_t j=0;j<p.size();++j){
        if(k && p[k-1]==p[j])--k;
        else {
            if(k!=j)p[k]=std::move(p[j]);
            ++k;
        }
    }
    p.resize(k);
}
Poly sum(Poly a,const Poly& b){
    a.insert(a.end(),b.begin(),b.end());
    clean(a);
    return a;
}
Poly product(const Poly& a,const Poly& b){
    if(a==b)return a;
    Poly r;
    for(auto& x:a)for(auto& y:b){
        r.emplace_back();
        set_union(x.begin(),x.end(),y.begin(),y.end(),back_inserter(r.back()));
    }
    clean(r);
    return r;
}
struct Expansion {
    const Computation& c;
    const Rows& factors;
    vector<const Row*> def;
    unordered_map<Id,Poly> cache[2];
    Expansion(const Computation& c)
      :c(c),factors(ring.monomials()),def(factors.size()){
        assert(max_gap==9);
        for(const auto& [q,i]:ring.aliases)def.at(i)=&q;
        for(Id i=1;i<factors.size();i++){
            if(variable(i))continue;
            for(Id j:def[i]?*def[i]:factors[i])assert(j<i);
        }
    }
    bool variable(Id i)const{
        return i && !def.at(i) && factors.at(i)==Row{i};
    }
    Poly row(const Row& q,bool pivots){
        Poly p;
        for(Id i:q){
            const auto& z=expand(i,pivots);
            p.insert(p.end(),z.begin(),z.end());
        }
        clean(p);
        return p;
    }
    // First pass uses definitions alone. When substituting for a
    // variable use a signed pivot in preference to a definition.
    const Poly& expand(Id i,bool pivots){
        auto& memo=cache[pivots];
        if(memo.count(i))return memo.at(i);
        Poly p;
        if(!i)p=Poly{Row{}};
        else if(pivots && c.equations.pivots.count(i)){
            Row q=c.equations.pivots.at(i);
            assert(!q.empty() && q.back()==i);q.pop_back();
            for(Id j:q)assert(j<i);
            p=row(q,true);
        }else if(variable(i))p=Poly{Row{i}};
        else if(def.at(i))p=row(*def[i],pivots);
        else {
            p=Poly{Row{}};
            for(Id j:factors.at(i))p=product(p,expand(j,pivots));
        }
        return memo.emplace(i,std::move(p)).first->second;
    }
    Poly substitute(const Poly& p){
        Poly z;
        for(auto& t:p){
            Poly q{Row{}};
            for(Id i:t){
                assert(variable(i));
                q=product(q,expand(i,true));
            }
            z.insert(z.end(),q.begin(),q.end());
        }
        clean(z);
        return z;
    }
};
int Y(int s,Id m){return cell(199,s,m);}
int T(int s,Id m){return cell(198,s,m);}

// Deliberately take the entries before a final reduction by all pivots.
// The signed equations are then applied explicitly below.
Row entry(const Computation& c,int x,int y,int i=0){
    assert(h(x,y)<=1 && P.gap(x,y)<=max_gap);
    if(!h(x,y))return {};
    int d=P.degree(x,y);
    assert(d>=0 && d<=c.stored_width(P.gap(x,y)) && i<alg.count[d]);
    Row r;
    for(auto& [a,q]:c.operation(x,y))
        if(a==alg.base[d]+i)plus_in(r,q);
    return r;
}

Poly projection(const Computation& c,Expansion& e){
    int x=Y(19,1),a=Y(21,2),b=Y(21,4);
    List inputs{x};append(inputs,199,20,27);
    direct(inputs,{T(22,4)});
    for(int z:inputs)assert(entry(c,z,T(22,4))==(z==Y(20,2)?one:zero));
    int blocked=Y(20,2);
    for(int z:inputs)assert(!h(z,blocked));
    inputs.erase(find(inputs.begin(),inputs.end(),blocked));
    List outputs{T(25,1),T(25,2),T(25,4),T(25,16),T(26,16),
                 T(27,2),T(28,4),T(28,8)};
    direct(inputs,outputs);ac(outputs);
    auto D=[&](int z,int s,Id m){return entry(c,z,T(s,m));};
    auto Q=[&](int z) {
        Row r=D(z,28,4);
        plus_in(r,D(z,28,8));plus_in(r,D(z,25,2));
        return r;
    };
    auto adjusted=[&](int z){
        auto r=e.row(Q(z),false);
        r=sum(r,product(e.row(D(z,25,1),false),e.row(Q(a),false)));
        return sum(r,product(e.row(D(z,25,4),false),e.row(Q(b),false)));
    };
    for(int z:inputs){
        assert(D(z,26,16)==(z==Y(22,4)?one:zero));
        assert(D(z,25,16)==((z==Y(22,1)||z==Y(22,4))?one:zero));
        if(z==x || z==Y(22,1) || z==Y(22,4))continue;
        assert(adjusted(z).empty());
    }
    return adjusted(x);
}

void run(const Computation& c) {
    Expansion e(c);
    Poly d=projection(c,e);
    List inputs;append(inputs,199,28,32);
    direct(inputs,{T(33,1)});
    Row r=entry(c,Y(28,2),T(33,1));
    for(int z:inputs)
        assert(entry(c,z,T(33,1))==(z==Y(28,2)?r:z==Y(28,4)?one:zero));
    cout<<"PASS common projection and final scalar row"<<endl;
    // These indices select rows in this run of the solver.
    const Row selected{
        206583,206857,207616,211115,213647,267749,281065,328255,329050,
        363515,363535,363601,363604,364414,367226,391328,420148,423354,
        428049,430782,438393,441960,443589,452417,453394,453603,461597,
        473202,473652,485997,486476,540958,550006,550009,550773,564781,
        577397,594096,608890,608891,611945,616629,625059,625351,625473,
        635919,639952,645391,649781,649848,661600,663410,664868,670483,
        676113,679212,681628,738772,759243,770776,788950,806128,831609,
        834286,838615,843202,843209,845435,846633,848014,858176,862298,
        864026,869647,872245,872762,888365,890951,893100,893388,907545,
        907624,907878,907889,910295,911925,912242,934130,941702,943601,
        949106,985612,1030794,1032513,1034199,1034205,1040983,1041366,1055171,
        1069617,1072986,1082991,1083042,1091213,1092962,1110954,1111091,1112055,
        1116361,1131565,1136843,1226945};
    Row rows;
    for(Id i:selected)plus_in(rows,c.equations.pivots.at(i));
    Poly d0=sum(d,e.row(rows,false));
    Poly f=e.substitute(d0);
    cout<<"Terms after "<<selected.size()<<" equations: "<<d0.size()
        <<", after substitution: "<<f.size()<<endl;

    // The signed pivot for this product gives a second expression
    // for it. Their sum is zero in every solution.
    const Id i=205163;
    assert(c.equations.pivots.count(i) && e.factors.at(i).size()>1);
    Poly z{Row{}};
    for(Id j:e.factors.at(i))z=product(z,e.expand(j,true));
    Poly diff=sum(z,e.expand(i,true));
    auto a=entry(c,cell(207,25,1),cell(212,27,8),2);
    Poly A=e.row(a,true);
    assert(f==product(A,diff));
    cout<<"PASS both tests at 28 vanish on the lift from 19"<<endl;

}
}
void check(const Computation& c){trans19::run(c);}
