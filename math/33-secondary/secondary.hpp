// The two linear systems for V and its change of placement.
#pragma once
#include "tower.hpp"

using Operation = vector<pair<int,Row>>;
using Matrix = unordered_map<Id,Operation>;
Id pair_key(int x,int y) { return (Id(x)<<13) | Id(y); }

// Store the longest chain of direct comparisons, adding one span at a time.
struct Order {
    vector<vector<unsigned char>> height;
    vector<vector<int>> direct;

    void edge(int x, int y) {
        assert(height[x][y]==0);
        height[x][y]=1;
        direct[x].push_back(y);
    }
    void reach(int span) {
        for (int x=0; x<int(P.cells.size()); ++x) {
            int grade=P.cells[x].s+span;
            if (grade>last_grade) continue;
            for (int z : direct[x]) {
                int rest=grade-P.cells[z].s;
                if (rest<=0) continue;
                // A step lowering the stem by one needs two or more grades.
                for (int n=max(left_stem,P.cells[z].n-rest/2); n<=right_stem; ++n)
                    for (int y : P.group[n][grade])
                        if (height[z][y])
                            height[x][y]=max<int>(height[x][y],1+height[z][y]);
            }
        }
    }
    void start(Matrix& delta) {
        size_t n=P.cells.size();
        height.resize(n,vector<unsigned char>(n));
        direct.resize(n);
        for (int x=0; x<int(n); ++x)
            for (auto [y,mask] : P.cells[x].out) {
                edge(x,y);
                auto& op=delta[pair_key(x,y)];
                bits(mask,[&](int k){op.push_back({alg.base[P.degree(x,y)]+k,{0}});});
            }
        reach(2);
    }

    // All nonnegative three-grade operations are allowed here. We need
    // longer chains only when the maximal step spans at most three grades.
    // In particular a four-grade step of negative operation degree is
    // irrelevant to every chain test and contributes zero as an operation.
    void extend(int span, const Matrix& values, int width) {
        for (int d=0; d<=1+right_stem-left_stem; ++d)
            P.each(d,span,1,0,[&](int x,int y) {
                if (height[x][y]) return;
                if (span>=3 || d>width || values.count(pair_key(x,y))) edge(x,y);
            });
        reach(span+1);
    }
} order;

struct Component {
    int u,b;
    Row value;
};

struct Secondary {
    // For each pair of primary arrows, compute the section of the total
    // product before applying the final left factor.
    unordered_map<Id,vector<pair<int,int>>> sections;
    const vector<pair<int,int>>& section(int x, int y) {
        Id key=pair_key(x,y);
        auto [it,fresh]=sections.try_emplace(key);
        auto& result=it->second;
        if (!fresh) return result;
        Id lo=0;
        array<Id,Algebra::Y> high{};
        int d=P.degree(x,y)+1;
        assert(0<=d && d<=22);
        for (auto [z,a] : P.cells[x].out)
            for (auto [w,b] : P.cells[y].in)
                if (z==w) bits(b,[&](int i) {
                    bits(a,[&](int j) {
                        int l=alg.base[P.degree(z,y)]+i, r=alg.base[P.degree(x,z)]+j;
                        Id m=alg.mul[l][r];
                        high[0] ^= (lo&m) ^ alg.two[l][r];
                        lo ^= m;
                        for (auto [u,v] : alg.yy[l][r]) high[u] ^= v;
                    });
                });
        assert(!lo);
        for (int u=0; u<alg.parts; ++u)
            bits(high[u],[&](int k){result.emplace_back(u,alg.base[d-alg.ydegree[u]]+k);});
        return result;
    }
    Id rhs(int x,int y) {
        Id value=0;
        for (auto [z,h] : P.cells[y].in)
            if (order.height[x][z]==2)
                for (auto [u,b] : section(x,z))
                    bits(h,[&](int i){value ^= alg.theta(alg.base[P.degree(z,y)]+i,u,b);});
        return value;
    }

#ifdef PI200_PRIMARY_ONLY
    static constexpr int width=secondary_width, keep=keep_width;
#else
    static constexpr int width=19;
    static constexpr int keep=18;
#endif
    // Gauge choices on V and on L are made independently. In the latter
    // calculation K is allowed only on nonzero primary entries.
    unordered_set<Id> normalize_coordinates(bool diff) {
        System coordinates;
        unordered_set<Id> zero;
        for (int d=1; d<=width; ++d) {
            vector<tuple<int,size_t,Id,Row>> candidates;
            P.each(d,2,1,0,[&](int x,int y) {
                int h=order.height[x][y];
                if (diff && h!=2) return;
                Rows rows=P.coboundary(x,y,d,[&](int a,int b,int i) {
                    if (diff && !order.height[a][b]) return Id(0);
                    return P.local(a,b,i,0);
                });
                int priority=h==2 ? 1 : 0;
                if (!diff && (P.cells[x].n<180 || P.cells[y].n>203 || d>8)) priority=2;
                for (int i=0; i<alg.count[d]; ++i)
                    if (!rows[i].empty())
                        candidates.emplace_back(priority,rows[i].size(),P.local(x,y,i),std::move(rows[i]));
            });
            sort(candidates.begin(),candidates.end());
            for (auto& [p,length,key,row] : candidates)
                if (coordinates.add(row)) zero.insert(key);
        }
        assert(zero.size()==coordinates.pivots.size());
        return zero;
    }

    void solve(bool diff, Matrix& result) {
        auto zero=normalize_coordinates(diff);
        auto label=[&](int x,int y,int k) {
            if (diff && order.height[x][y]!=2) return Id(0);
            Id v=P.local(x,y,k);
            return zero.count(v) ? Id(0) : v;
        };
        System equations;
        if (!diff)
            for (const Column& c : P.second) {
                int x=P.index(c.n,c.s,c.x);
                for (int y : P.group[c.n-1][c.s+2]) {
                    Row r{P.local(x,y,0)};
                    for (auto [k,m] : c.values)
                        if (m>>P.cells[y].i & 1) r.push_back(k);
                    equations.add(r);
                }
            }
        for (int d=1; d<=width+1; ++d)
            P.each(d,3,2,1,[&](int x,int y) {
                Rows rows=P.coboundary(x,y,d,label);
                if (!diff) bits(rhs(x,y),[&](int i){rows[i].push_back(0);});
                for (auto& row : rows) equations.add(row);
            });
#ifndef PI200_PRIMARY_ONLY
        if (!diff) {
            assert(equations.reduce({6}).empty());
            for (auto [n,s,i,j] : {tuple{199,14,0,10},tuple{200,15,7,3}}) {
                int x=P.index(n,s,i), y=P.index(n-1,s+2,j);
                assert(equations.reduce({P.local(x,y,0)}).empty());
            }
            cout << "Second chart parameter q6 = 0" << endl;
        }
#endif
        cout << (diff ? "L" : "V") << " gauge " << zero.size()
             << ", independent equations " << equations.pivots.size() << endl;
        equations.flatten();
        for (int d=0; d<=keep; ++d)
            P.each(d,2,1,0,[&](int x,int y) {
                for (int i=0; i<alg.count[d]; ++i)
                    if (Id v=label(x,y,i)) {
                        Row r=equations.reduce({v});
                        if (r.empty()) continue;
                        if (diff) assert(r.front()!=0);
                        result[pair_key(x,y)].emplace_back(alg.base[d]+i,std::move(r));
                    }
            });
    }
};
