// Include after sigma_common.hpp and <fstream>. BETA_OUT is a temporary file.
void thetab(const Computation& c) {
    using namespace sigma;
    const MatrixTest m{c};
    const int y=cell(185,16,2);
    Row rho;
    for(int x:{cell(184,12,1),cell(186,12,1),cell(186,12,2)}){
        assert(h(x,y)<=1);
        plus_in(rho,m.entry(x,y));
    }
    assert(!rho.empty());
    ofstream out(BETA_OUT);
    auto save=[&](const Row& r){
        out<<r.size();
        for(Id k:r)out<<" "<<k;
        out<<"\n";
    };
    save(rho);
    for(int g:{2,3}) {
        for(const auto& [key,F]:c.values[g][0]){
            int x=key>>13,y=key&8191;
            auto& a=P.cells[x];auto& b=P.cells[y];
            if(a.n<182||a.n>204||b.n<182||b.n>204||a.s<9||b.s>20||P.degree(x,y)>18-2*g)continue;
            for(const auto& [j,v]:F){
                auto r=c.equations.reduce(v);
                // An empty reduced row still retains the original ordinary edge.
                out<<a.n<<" "<<a.s<<" "<<a.i<<" "<<b.n<<" "<<b.i<<" "<<j<<" ";
                save(r);
            }
        }
        out<<"-1\n";
    }
    assert(out);
}
