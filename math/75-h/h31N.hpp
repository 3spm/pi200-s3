#include "_SIGMA_"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    vector<string> labels={_CELLS_};
    auto unit=[&](string name){
        auto p=find(labels.begin(),labels.end(),name);
        assert(p!=labels.end() && count(labels.begin(),labels.end(),name)==1);
        return int(p-labels.begin());
    };
    List S{unit("X31/1t"),unit("X31/2t"),unit("X31/4t")},D;
    for(int i:{1,2,4,8,16,32,64})D.push_back(unit("Y31/"+to_string(i)+"*"));
    direct(S,D);
    for(int x:S)for(int y:D) {
        if(x==S[0] && (y==D[3] || y==D[4]))continue;
        assert(m.entry(x,y)==(x==S[1] && y==D[3]?one:zero));
    }
    Row r=m.entry(S[0],D[4]);
    int z=unit("Y32/2*");
    for(int y:D)assert(!h(y,z));
    append(S,199,32,32);
    direct(S,{z});
    for(size_t i=3;i<S.size();i++)assert(m.entry(S[i],z)==zero);
    Row v=m.entry(S[1],z);
    assert(m.entry(S[2],z)==v);
    plus_in(v,m.entry(S[0],z));
    // Every residual monomial has factor r.
    assert(r.size()==1 && ring.monomials().at(r[0])==r);
    for(Id j:v){
        const auto& a=ring.monomials().at(j);
        assert(count(a.begin(),a.end(),r[0])==1);
    }
    cout<<"PASS normalized coevaluation from the top at 31"<<endl;
}
