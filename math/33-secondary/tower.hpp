// Finite tables for the known primary arrows and the signed pair algebra.
#pragma once
#include "linear.hpp"

#ifdef PI200_WINDOW
#include "window.hpp"
#else
constexpr int left_stem=177, right_stem=214, first_grade=10, last_grade=26;
constexpr int max_gap=5;
#endif

struct Algebra {
    static constexpr int N=325, Y=12;
    int count[28]{}, base[28]{}, degree[N]{}, ydegree[Y]{}, parts=0, width=0;
    Id mul[N][N]{}, two[N][N]{}, correction[N][Y]{};
    vector<pair<int,Id>> yy[N][N];

    void read() {
        int n;
        cin >> width >> n >> parts;
        assert(22 <= width && width <= 27 && n <= N && parts <= Y);
#ifdef PI200_WINDOW
        assert(secondary_width+2 <= band_width[1] && band_width[1] <= width);
#endif
        int index = 0;
        for (int d=0; d<=width; ++d) {
            cin >> count[d];
            assert(0 < count[d] && count[d] <= 32);
            base[d] = index;
            for (int i=0; i<count[d]; ++i) degree[index++] = d;
        }
        assert(index == n);
        for (int i=0; i<parts; ++i) cin >> ydegree[i];
        for (int a=0; a<n; ++a) {
            for (int b=0; b<n && degree[a]+degree[b]<=width; ++b) {
                int length;
                cin >> mul[a][b] >> two[a][b] >> length;
                while (length--) {
                    int u;
                    Id mask;
                    cin >> u >> mask;
                    yy[a][b].emplace_back(u, mask);
                }
            }
            for (int u=0; u<parts; ++u) cin >> correction[a][u];
        }
        for (int u=0; u<parts; ++u) assert(correction[0][u] == 0);
        assert(cin);
    }

    // Action of a left factor on a section component indexed by u,b.
    // u=0 is the carry of the integer lift. Positive u are the Y terms.
    Id theta(int a, int u, int b) const {
        Id result = 0;
        int d = degree[a]+ydegree[u]-1;
        bits(correction[a][u],[&](int k) {
            assert(d >= 0 && d+degree[b] <= width);
            result ^= mul[base[d]+k][b];
        });
        return result;
    }
} alg;

struct Cell {
    int n,s,i;
    vector<pair<int,Id>> in,out;
};

struct Column {
    int n,s;
    Id x;
    vector<pair<Id,Id>> values;
    Row boundaries;
};

struct Primary {
    vector<Cell> cells;
    vector<int> group[right_stem+1][last_grade+1];
    vector<Column> second,third;
    int index(int n, int s, int i) const { return group[n][s].at(i); }
    int degree(int x,int y) const { return cells[y].n-cells[x].n+1; }
    int gap(int x,int y) const { return cells[y].s-cells[x].s; }
    void read() {
        int length;
        cin >> length;
        while (length--) {
            int n,s,count;
            cin >> n >> s >> count;
            assert(left_stem<=n && n<=right_stem && first_grade<=s && s<=last_grade);
            assert(count>0 && count<32 && group[n][s].empty());
            for (int i=0; i<count; ++i) {
                group[n][s].push_back(cells.size());
                cells.push_back({n,s,i,{},{}});
            }
        }
        assert(cells.size()<8192);
        cin >> length;
        while (length--) {
            int n,s,i,m,j;
            Id value;
            cin >> n >> s >> i >> m >> j >> value;
            int x=index(n,s,i), y=index(m,s+1,j);
            assert(value && 1<=degree(x,y) && degree(x,y)<=alg.width);
            cells[x].out.emplace_back(y,value);
            cells[y].in.emplace_back(x,value);
        }
        for (int g : {2,3}) {
            int n;
            while (cin >> n && n!=-1) {
                Column c;
                c.n=n;
                cin >> c.s >> c.x >> length;
                assert(n>left_stem && n<=204 && c.s>=first_grade && c.s+g<=last_grade);
                c.values.resize(length);
                for (auto& [k,m] : c.values) {
                    cin >> k >> m;
                    assert(k<cutoff);
                }
                if (g==3) {
                    cin >> length;
                    c.boundaries.resize(length);
                    for (Id& m : c.boundaries) cin >> m;
                }
                (g==2 ? second : third).push_back(std::move(c));
            }
        }
        assert(cin);
    }

    // Iterate over endpoints of a signed equation with operation degree d.
    // Its right endpoint has stem n+d-2. A single operation uses offset 1.
    template<class F>
    void each(int d, int g, int offset, int margin, F visit) const {
        for (int n=left_stem+margin; n<=right_stem; ++n) {
            int m=n+d-offset;
            if (m<left_stem || m>right_stem-margin) continue;
            for (int s=first_grade; s+g<=last_grade; ++s)
                for (int x : group[n][s])
                    for (int y : group[m][s+g]) visit(x,y);
        }
    }

    // Labels are injective within one grade difference. K has shift 0.
    Id local(int x, int y, int k, int shift=1) const {
        int d=degree(x,y)-1+shift;
        assert(0<=d && d<=alg.width && 0<=k && k<alg.count[d]);
        return (Id(d+1)<<23) | (Id(x)<<10) | (Id(cells[y].i)<<5) | Id(k);
    }

    // delta M + M delta. The argument supplies labels for the entries of
    // M, returning zero for an omitted or normalized coordinate.
    template<class F>
    Rows coboundary(int x, int y, int d, F label) const {
        Rows rows(alg.count[d]);
        for (auto [z,h] : cells[y].in) {
            int a=degree(z,y), b=d-a;
            if (b<0) continue;
            for (int j=0; j<alg.count[b]; ++j) {
                Id key=label(x,z,j);
                if (!key) continue;
                Id mask=0;
                bits(h,[&](int i){mask ^= alg.mul[alg.base[a]+i][alg.base[b]+j];});
                bits(mask,[&](int i){rows[i].push_back(key);});
            }
        }
        for (auto [z,h] : cells[x].out) {
            int b=degree(x,z), a=d-b;
            if (a<0) continue;
            for (int i=0; i<alg.count[a]; ++i) {
                Id key=label(z,y,i);
                if (!key) continue;
                Id mask=0;
                bits(h,[&](int j){mask ^= alg.mul[alg.base[a]+i][alg.base[b]+j];});
                bits(mask,[&](int j){rows[j].push_back(key);});
            }
        }
        return rows;
    }
} P;
