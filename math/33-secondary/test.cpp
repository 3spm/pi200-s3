// Signed rows on compressed intervals of the minimal primary resolution.
#include "secondary.hpp"

struct Computation {
    System equations;
    Matrix values[max_gap+1][max_gap-1];
#ifdef PI200_WINDOW
    static constexpr auto width=band_width;
#elif defined(PI200_NU)
    int width[6]={0,21,Secondary::keep,15,12,9};
#else
    int width[6]={0,21,Secondary::keep,14,10,5};
#endif
    unordered_map<Id,vector<Component>> sections;

    int stored_width(int g) const {
#ifdef PI200_EXTENDED
        // No further equations use the last matrix. Only its scalar
        // entries are inspected. Leave every higher comparison possible.
        if (g==max_gap) return 0;
#endif
        return width[g];
    }

    void start() {
        order.start(values[1][0]);
        Matrix v,l;
        {
            Secondary s;
            s.solve(false,v);
            s.solve(true,l);
        }
        // Each shifted placement has a separate copy of the homogeneous
        // secondary solution. The unshifted V is shared by every copy.
        for (int p=0; p<=max_gap-2; ++p) {
            auto add=[&](const Matrix& m,int tag) {
                Row keys;
                for (auto& [k,e] : m) keys.push_back(k);
                sort(keys.begin(),keys.end());
                for (Id k : keys) {
                    if (p && order.height[k>>13][k&8191]!=2) continue;
                    auto& dst=values[2][p][k];
                    for (auto& [a,r] : m.at(k)) {
                        Row u;
                        for (Id index : r) u.push_back(ring.variable(tag,index));
                        normalize(u);
                        auto j=find_if(dst.begin(),dst.end(),[&](auto& t){return t.first==a;});
                        if (j==dst.end()) dst.emplace_back(a,std::move(u));
                        else plus_in(j->second,u);
                    }
                }
            };
            add(v,0);
            if (p) add(l,p);
        }
        order.extend(2,values[2][0],width[2]);
    }

    const Operation& operation(int x,int y,int p=0) const {
        static const Operation empty;
        int h=order.height[x][y], d=P.degree(x,y), g=P.gap(x,y);
        if (!h || d<0) return empty;
        assert(h<=2 && 1<=g && g<=max_gap && d<=stored_width(g));
        if (h==1) p=0;
        assert(0<=p && p<=max_gap-2);
        const auto& m=values[g][p];
        auto it=m.find(pair_key(x,y));
        return it==m.end() ? empty : it->second;
    }

    template<class F>
    void middle(int x,int y,int low,int high,F visit) const {
        assert(left_stem<=low && high<=right_stem);
        for (int s=P.cells[x].s+1; s<P.cells[y].s; ++s)
            for (int n=low; n<=high; ++n)
                for (int z : P.group[n][s])
                    if (order.height[x][z] && order.height[z][y]) visit(z);
    }

    // A two-step subinterval inside a triple. Both factors are direct.
    // Accumulate the binary digit of weight two and the Y components
    // before taking the right-linear section.
    const vector<Component>& section(int x,int y) {
        Id key=pair_key(x,y);
        if (sections.count(key)) return sections.at(key);
        assert(order.height[x][y]==2);
        int d=P.degree(x,y)+1;
        assert(0<=d && d<=alg.width);
        Rows low(alg.count[d]);
        map<int,Row> high;
        int n=P.cells[x].n,m=P.cells[y].n;
        int lo=n-(P.gap(x,y)>2);
        int hi=m+(P.gap(x,y)>2);
        middle(x,y,lo,hi,[&](int z) {
            assert(order.height[x][z]==1 && order.height[z][y]==1);
            for (auto& [a,f] : operation(z,y))
                for (auto& [b,g] : operation(x,z)) {
                    Row p=ring.product(f,g);
                    bits(alg.mul[a][b],[&](int k) {
                        plus_in(high[k],ring.product(low[k],p));
                        plus_in(low[k],p);
                    });
                    bits(alg.two[a][b],[&](int k){plus_in(high[k],p);});
                    for (auto [u,mask] : alg.yy[a][b])
                        bits(mask,[&](int k){plus_in(high[32*u+k],p);});
                }
        });
        auto& result=sections[key];
        for (auto& [key2,p] : high) if (!p.empty()) {
            int u=key2/32, e=d-alg.ydegree[u];
            assert(e>=0 && key2%32<alg.count[e]);
            result.push_back({u,alg.base[e]+key2%32,std::move(p)});
        }
        return result;
    }

    // Add all terms apart from the linear coboundary of the new unknown.
    // For p>0 add the unshifted relation to its translate. The correction
    // cancels because every arrow of every triple is direct.
    void complete(int x,int y,int p,Rows& rows) {
        int n=P.cells[x].n,m=P.cells[y].n;
        int low=n-(P.gap(x,y)>=5 ? 2 : 1);
        middle(x,y,low,m+1,[&](int z) {
            int a=P.gap(x,z), b=P.gap(z,y);
            if (a>=2 && b>=2 && P.degree(x,z)>=0) {
                auto add=[&](int shift) {
                    for (auto& [u,f] : operation(z,y,shift+a-1))
                        for (auto& [v,g] : operation(x,z,shift))
                            bits(alg.mul[u][v],[&](int k) {
                                ring.append_product(rows.at(k),f,g);
                            });
                };
                add(0);
                if (p) add(p);
            }
            if (!p && order.height[x][z]==2 && P.degree(z,y)>0) {
                assert(order.height[z][y]==1);
                auto& sec=section(x,z);
                for (auto& [u,f] : operation(z,y))
                    for (auto& c : sec)
                        bits(alg.theta(u,c.u,c.b),[&](int k) {
                            ring.append_product(rows.at(k),f,c.value);
                        });
            }
        });
    }

    // The common third chart, with a separate affine boundary variable
    // for every indicated direction and input vector. Include the carry
    // of each scalar second column sum through the final Sq^1.
    void spherical() {
        Id boundaries=0;
        for (const Column& c : P.third) {
            boundaries+=c.boundaries.size();
            for (int y : P.group[c.n-1][c.s+3]) {
                int j=P.cells[y].i;
                Row r;
                for (auto [k,m] : c.values)
                    if (m>>j & 1) r.push_back(ring.variable(30,k));
                for (Id i=0; i<c.boundaries.size(); ++i)
                    if (c.boundaries[i]>>j & 1) r.push_back(ring.variable(31,boundaries-i));
                bits(c.x,[&](int i){r.push_back(P.local(P.index(c.n,c.s,i),y,0));});
                for (auto [z,h] : P.cells[y].in) if (P.cells[z].n==c.n-1) {
                    assert(h==1);
                    Row low;
                    bits(c.x,[&](int i) {
                        for (auto& [a,p] : operation(P.index(c.n,c.s,i),z)) {
                            assert(a==0);
                            ring.append_product(r,p,low);
                            plus_in(low,p);
                        }
                    });
                    assert(low.empty());
                }
                equations.add(r);
            }
        }
    }

#ifdef PI200_EXTENDED
    // At span g use loops only on direct arrows and, at placement zero,
    // on the nulls chosen for omitted comparisons of span g-1. A loop
    // here changes no previously computed operation. See section 42.
    void normalize_span(int g,int p) {
        System independent;
        for (int d=1; d<=width[g]; ++d) {
            vector<tuple<int,size_t,Id,Row>> candidates;
            P.each(d,g,1,0,[&](int x,int y) {
                int h=order.height[x][y];
                if (h>=3 || (p && h!=2)) return;
                Rows rows=P.coboundary(x,y,d,[&](int a,int b,int i) {
                    int k=order.height[a][b];
                    return k==1 || (!p && k==0) ? P.local(a,b,i,0) : Id(0);
                });
                for (int i=0; i<alg.count[d]; ++i)
                    if (!rows[i].empty())
                        candidates.emplace_back(h==2,rows[i].size(),P.local(x,y,i),
                                                std::move(rows[i]));
            });
            sort(candidates.begin(),candidates.end());
            for (auto& [priority,length,key,row] : candidates)
                if (independent.add(row)) equations.add({key});
        }
    }

    void refine(int g) {
        // Only empty intervals may be removed. An interval with a chain
        // remains in the order even if its pair operation is zero.
        for (auto it=values[g][0].begin(); it!=values[g][0].end();) {
            Id k=it->first;
            bool keep=order.height[k>>13][k&8191]!=0;
            for (auto& [a,r] : it->second)
                if (!keep && !equations.reduce(r).empty()) keep=true;
            if (keep) ++it;
            else it=values[g][0].erase(it);
        }
        for (int i=2; i<=g; ++i)
            for (int p=0; p<=max_gap-i; ++p)
                for (auto& [key,q] : values[i][p])
                    for (auto& [a,r] : q) r=equations.reduce(r);
        sections.clear();
    }
#endif

    void stage(int g,int p) {
        auto keep=[&](int x,int y) {
            int h=order.height[x][y];
            return h<3 && (!p || h==2);
        };
        if (g==3 && !p) spherical();
#ifdef PI200_EXTENDED
        normalize_span(g,p);
        ring.product_limit = g==3 ? 500 : g==4 ? 70 : g==5 ? 30 : 12;
#endif
        int count=0, omitted=0;
        for (int d=0; d<=width[g]+1; ++d)
            P.each(d,g+1,2,g/2,[&](int x,int y) {
                if (order.height[x][y]>=4) return;
                Rows rows=P.coboundary(x,y,d,[&](int a,int b,int i) {
                    assert(order.height[a][b]<3);
                    return keep(a,b) ? P.local(a,b,i) : Id(0);
                });
                try {
                    complete(x,y,p,rows);
                } catch (const Omit&) {
                    ++omitted;
                    return;
                }
                for (const Row& r : rows)
                    if (!r.empty()) {equations.add(r); ++count;}
            });
        cout << "Span " << g+1 << ", shift " << p << ", rows " << count
             << ", omitted endpoint pairs " << omitted << endl;

        // Solve for the new operation. Residual local unknowns become
        // independent Boolean variables of a new type. For p>0 add the
        // resulting difference back to the ordinary placement.
        for (int d=0; d<=stored_width(g); ++d)
            P.each(d,g,1,0,[&](int x,int y) {
                if (!keep(x,y)) return;
                Id key=pair_key(x,y);
                Operation out;
                for (int i=0; i<alg.count[d]; ++i) {
                    int a=alg.base[d]+i;
                    Row r=equations.reduce({P.local(x,y,i)});
                    for (Id& k : r)
                        if (k>=cutoff) k=ring.variable(100+g*max_gap+p,k);
                    normalize(r);
                    if (p) {
                        auto it=values[g][0].find(key);
                        if (it!=values[g][0].end())
                            for (auto& [b,q] : it->second) if (a==b) plus_in(r,q);
                    }
                    if (!r.empty()) out.emplace_back(a,std::move(r));
                }
                if (!out.empty()) values[g][p].emplace(key,std::move(out));
            });
        equations.forget_local();
    }

    void run() {
        start();
        for (int g=3; g<=max_gap; ++g) {
            order.reach(g+1);
            for (int p=0; p<=max_gap-g; ++p) stage(g,p);
#ifdef PI200_EXTENDED
#ifdef PI200_STAGE_EQUATIONS
            {
#include PI200_STAGE_EQUATIONS
            }
#endif
            refine(g);
#endif
            order.extend(g,values[g][0],stored_width(g));
        }
    }

    Row scalar(int x,int y,int p=0) const {
        assert(P.degree(x,y)==0);
        auto& op=operation(x,y,p);
        if (op.empty()) return {};
        assert(op.size()==1 && op.front().first==0);
        return equations.reduce(op.front().second);
    }
#ifndef PI200_WINDOW
    void test() const {
        const int x=P.index(200,13,3);
        vector<int> inputs{x};
        for (int u : P.group[200][14]) {
            assert(order.height[x][u]==0);
            inputs.push_back(u);
        }
        assert(inputs.size()==8);
        int a=P.index(199,16,8);
        int b=P.index(199,17,0), c=P.index(199,17,1), d=P.index(199,17,2);
        int e=P.index(199,18,4);
        for (int y : {a,b,c,d,e}) {
            int t=P.cells[y].s;
            // No later stem-200 input reaches these outputs in one or two
            // grades. X15 is checked separately for the three-grade span.
            for (int s=max(15,t-2); s<t; ++s)
                for (int u : P.group[200][s]) assert(!order.height[u][y]);
            for (int u : inputs) {
                assert(order.height[u][y]<=2);
                middle(u,y,199,200,[&](int z) {
                    assert(order.height[u][z]==1 && order.height[z][y]==1);
                    if (P.cells[z].n==199) assert(scalar(u,z).empty());
                    else assert(scalar(z,y).empty());
                });
            }
        }
        for (int z : P.group[200][15]) {
            assert(order.height[z][e]==1);
            assert(scalar(z,e).empty());
        }

        // Both tests at grade 17 vanish for every correction u. The grade
        // 18 test is one plus q times the grade 16 test, coefficientwise.
        Row q=scalar(P.index(200,14,0),e,1);
        for (int u : inputs) {
            int p=P.cells[u].s-13;
            Row first=(u==x || ((1<<P.cells[u].i)&69)) ? Row{0} : Row{};
            assert(scalar(u,a,p)==first);
            assert(scalar(u,b,p).empty());
            assert(scalar(u,c,p)==scalar(u,d,p));
            Row expected=first.empty() ? Row{} : q;
            if (u==x) plus_in(expected,Row{0});
            assert(scalar(u,e,p)==expected);
        }
        cout << "Y17 tests 1 and 6 vanish on X13[8] and all X14 corrections" << endl;
        cout << "Y16[256] = 1 + u1 + u4 + u64, Y18[16] = 1 + q Y16[256]" << endl;
        cout << "PASS z13 >= 1" << endl;
    }
#endif
};

#ifdef PI200_WINDOW
#include PI200_CHECK
#elif defined(PI200_NU)
#include "../39-nu/check.hpp"
#endif

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    alg.read();
    P.read();
    Computation c;
#ifdef PI200_WINDOW
#ifdef PI200_CHART_INPUT
    assert(!P.second.empty() && !P.third.empty());
#else
    assert(P.second.empty() && P.third.empty());
#endif
    cin >> ws;
    assert(cin.eof());
    c.run();
    check(c);
#else
    c.run();
    c.test();
#ifdef PI200_NU
    check_nu(c);
#endif
#endif
}
