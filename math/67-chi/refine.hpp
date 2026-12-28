// Optional consequences in the same Boolean ring as the signed equations.
// Called after all signed equations of span g+1 and before order refinement.
if (g == 3) {
    auto p=[](Id i){return ring.variable(30,i);};
    equations.add({p(1011),p(1012),0});
    for (Id i:{2409,2487,1130}) equations.add({p(i)});
    for (Id i:{2499,2330,1251,1155,2315,2099,2337,2249}) equations.add({0,p(i)});
}
const Rows& factors=ring.monomials();
const size_t cutoff_size=g>=5 ? 8 : 12;
for (int pass=0;pass<3;++pass) {
    size_t previous=equations.pivots.size();
    for (auto& [r,k]:ring.aliases) {
        if (r.size()>(g<=4 ? 60 : 32) || equations.pivots.count(k)) continue;
        auto q=equations.reduce(r);
        if (q.size()<=cutoff_size) {
            q.push_back(k);
            equations.add(q);
        }
    }
    unordered_map<Id,Row> short_rows;
    for (auto& [k,r]:equations.pivots) {
        if (r.size()>40 || factors.at(k).size()!=1) continue;
        Row t=equations.reduce({k});
        if (t.size()<=cutoff_size) short_rows[k]=std::move(t);
    }
    const size_t limit=factors.size();
    for (Id i=1;i<limit && factors.size()<limit+50000;++i) {
        const auto& v=factors[i];
        if (v.size()<2) continue;
        bool changed=false;
        size_t size=1;
        for (Id h:v) if (short_rows.count(h)) {
            changed=true;
            size*=short_rows.at(h).size();
        }
        if (!changed || size>30) continue;
        Row q;
        if (size) {
            // Multiplication can grow the factor array, so copy the indices.
            Row terms=v;
            q={0};
            for (Id h:terms)
                q=ring.product(q,short_rows.count(h) ? short_rows.at(h) : Row{h});
        }
        q.push_back(i);
        equations.add(q);
    }
    if (equations.pivots.size()==previous) break;
}
