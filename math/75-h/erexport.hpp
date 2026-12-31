// Rows for the two pure blocks of the fibre. Identical nonconstant
// labels keep their names across all gaps and on both blocks.
void erexport(const Computation& c) {
    constexpr int w[]={0,21,10,8,6,5,4,3,2,0};
    static_assert(max_gap==9);
    ofstream out(ER_OUT);
    for(int g=2;g<=9;g++){
        assert(c.stored_width(g)>=w[g]);
        for(const auto& [key,F]:c.values[g][0]){
            int x=key>>13,y=key&8191;
            const auto& a=P.cells[x];const auto& b=P.cells[y];
            if(a.n<192||a.n>204||b.n<192||b.n>204||a.s<12||b.s>24||
               P.degree(x,y)>w[g])continue;
            for(const auto& [j,v]:F){
                const Row r=c.equations.reduce(v);
                if(r.empty())continue;
                assert(alg.degree[j]==P.degree(x,y));
                out<<a.n<<" "<<a.s<<" "<<a.i<<" "<<b.n<<" "<<b.s<<" "<<b.i<<" "<<j<<" "<<r.size();
                for(Id k:r)out<<" "<<k;
                out<<"\n";
            }
        }
    }
    assert(out);
    // Keep even direct arrows whose labels vanish in a later reduction.
    ofstream edges(ER_EDGES);
    for(int x=0;x<int(P.cells.size());x++){
        const auto& a=P.cells[x];
        if(a.n<192||a.n>204||a.s<12)continue;
        for(int y:order.direct[x]){
            const auto& b=P.cells[y];
            if(b.n<192||b.n>204||b.s>24||b.s-a.s<2||b.s-a.s>9)continue;
            assert(order.height[x][y]==1);
            edges<<a.n<<" "<<a.s<<" "<<a.i<<" "<<b.n<<" "<<b.s<<" "<<b.i<<"\n";
        }
    }
    assert(edges);
}
