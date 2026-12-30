namespace trans13 {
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

// The scalar and Sq^1 sum from the partial Moore extension.
void run(const Computation& c){
    MatrixTest m{c};
    List inputs{cell(198,12,1),cell(198,14,16),cell(199,12,1)};
    List outputs{cell(198,17,4),cell(198,18,2)};
    direct(inputs,outputs);
    Row t;
    for(int x:inputs)for(int y:outputs)plus_in(t,m.entry(x,y));

    // The indices select signed pivot rows in this replay.
    const Row selected{
        218607,219263,221130,221158,221160,221161,226161,229201,
        267068,267490,294919,367812,369146,431772,496763,517489,
        543656,544450,595377,617957,617958,676345,871712};
    for(Id i:selected)plus_in(t,c.equations.pivots.at(i));
    Expansion e(c);
    Poly a=e.row(t,false);
    Poly b=e.substitute(a);
    assert(a.size()==2586 && b.size()==12);

    // Expand this abbreviation once by its signed pivot and once
    // by its definition, with signed substitution on each summand.
    const Id i=154386;
    assert(e.def.at(i) && c.equations.pivots.count(i));
    assert(b==sum(e.expand(i,true),e.row(*e.def.at(i),true)));
    cout<<"PASS Moore obstruction at T18[2] vanishes"<<endl;
}
}
