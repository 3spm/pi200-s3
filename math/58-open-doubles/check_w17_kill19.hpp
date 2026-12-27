#include <iostream>
#include <sstream>
#include <bitset>
#include <map>
#include <numeric>

static std::string fmt_row(const Row& r) {
    if (r.empty()) return "0";
    if (r.size() > 6) return "[" + std::to_string(r.size()) + "vars]";
    std::ostringstream os;
    for (size_t i = 0; i < r.size(); ++i) {
        if (i) os << "+";
        if (r[i] == 0) os << "1";
        else os << "v" << r[i];
    }
    return os.str();
}
static bool is_one(const Row& r) { return r.size() == 1 && r[0] == 0; }

void check(const Computation& c) {
    auto bit = [](int x) { return 1u << P.cells[x].i; };
    auto cell_name = [&](int x) {
        int n = P.cells[x].n, s = P.cells[x].s;
        std::string st = (n == 199 ? "Y" : n == 200 ? "X" : n == 201 ? "Z" : n == 202 ? "W" : "U" + std::to_string(n));
        return st + std::to_string(s) + "[" + std::to_string(bit(x)) + "]";
    };
    auto get_entry = [&](int x, int y, int d) -> std::pair<bool, Row> {
        int g = P.gap(x, y);
        if (g <= 0) return {true, {}};
        if (g == 1) {
            for (auto [j, v] : P.cells[x].out)
                if (j == y && P.degree(x, y) == d && (v & 1)) return {true, {0}};
            return {true, {}};
        }
        int h = order.height[x][y];
        if (h == 0) return {true, {}};
        if (h > 1 || g > max_gap || d > c.stored_width(g)) return {false, {}};
        int a = alg.base[d];
        for (auto& [k, r] : c.operation(x, y))
            if (k == a) return {true, c.equations.reduce(r)};
        return {true, {}};
    };

    // 1. Check Z21[2] and ALL Z20..Z26 preds in W17..W25 and X19..X25!
    //    Also check Y24[4], Y24[8], Y25[2], Y25[4], Y27[4] preds in X19..X26!
    std::cout << "=== 1. Check the 5 Y equations for X19[8] + X20[4] = 0 ===" << std::endl;
    for (auto [s, b] : std::vector<std::pair<int, Id>>{{24,4},{24,8},{25,2},{25,4},{27,4}}) {
        int y = P.index(199, s, countr_zero(b));
        std::cout << "  " << cell_name(y) << ":";
        for (int t = 19; t < s; ++t)
            for (int x : P.group[200][t]) {
                auto [ok, r] = get_entry(x, y, 0);
                if (!ok) std::cout << " " << cell_name(x) << "=BAD";
                else if (!r.empty()) std::cout << " " << cell_name(x) << "=" << fmt_row(r);
            }
        std::cout << std::endl;
    }

    std::cout << "\n=== 2. Check Z20..Z21 preds in W15..W20 (d0) and X19..X20 (Sq2) ===" << std::endl;
    for (int s : {20, 21}) {
        for (int y : P.group[201][s]) {
            std::cout << "  " << cell_name(y) << ":";
            for (int t = 15; t < s; ++t)
                for (int x : P.group[202][t]) {
                    auto [ok, r] = get_entry(x, y, 0);
                    if (!ok) std::cout << " " << cell_name(x) << "=BAD";
                    else if (!r.empty()) std::cout << " " << cell_name(x) << "=" << fmt_row(r);
                }
            for (int t = 19; t < s; ++t)
                for (int x : P.group[200][t]) {
                    auto [ok, r] = get_entry(x, y, 2);
                    if (!ok) std::cout << " " << cell_name(x) << "=BAD";
                    else if (!r.empty()) std::cout << " " << cell_name(x) << "=" << fmt_row(r);
                }
            std::cout << std::endl;
        }
    }

    std::cout << "\n=== 3. Check W17[1,2,4,8,16,32] -> Z22..Z25 (d0) ===" << std::endl;
    for (int s = 22; s <= 25; ++s) {
        for (int y : P.group[201][s]) {
            std::cout << "  " << cell_name(y) << ":";
            for (int x : P.group[202][17]) {
                auto [ok, r] = get_entry(x, y, 0);
                if (!ok) std::cout << " " << cell_name(x) << "=BAD";
                else if (!r.empty()) std::cout << " " << cell_name(x) << "=" << fmt_row(r);
            }
            std::cout << std::endl;
        }
    }

    // 4. Check exact W17..25 + X19..26 + Y20..28 system!
    //    Check Case A: W17 free (all 6 bits), X19[2,4] free, X19[1]=X19[16]=0
    //    Check Case B: W17[1]=W17[2], W17[4]=0 (i.e. math/54-grade23's exact normalization: W17 in <3,8,16,32>)
    //    Check Case C: W17[1]=W17[2]=W17[4]=0 (diagnostic: if W17[3]=0)
    //    Check Case D: SAME AS B but with X20[4] = X19[8] and W17[1] = X20[4] explicitly (same info as Z21[2]+5Y)
    std::vector<int> tests;
    for (int s = 20; s <= 28; ++s) for (int y : P.group[199][s]) tests.push_back(y);
    for (int s = 20; s <= 26; ++s) for (int y : P.group[201][s]) tests.push_back(y);

    std::vector<int> vars;
    std::map<int, int> var_idx;
    auto add_var = [&](int x) { var_idx[x] = (int)vars.size(); vars.push_back(x); };
    for (int s = 17; s <= 25; ++s) for (int x : P.group[202][s]) add_var(x);
    for (int s = 20; s <= 27; ++s) for (int x : P.group[200][s]) add_var(x);
    for (Id b : {1u, 2u, 4u, 16u, 8u}) add_var(P.index(200, 19, countr_zero(b)));
    int nV = (int)vars.size();
    int c_x8 = var_idx[P.index(200, 19, 3)];
    int c_x2 = var_idx[P.index(200, 19, 1)];
    int c_x4 = var_idx[P.index(200, 19, 2)];
    int c_x1 = var_idx[P.index(200, 19, 0)];
    int c_x16 = var_idx[P.index(200, 19, 4)];
    int c_w1 = var_idx[P.index(202, 17, 0)];
    int c_w2 = var_idx[P.index(202, 17, 1)];
    int c_w4 = var_idx[P.index(202, 17, 2)];

    struct Eq {
        std::string name;
        std::vector<std::pair<int, Row>> full;
    };
    std::vector<Eq> eqs;
    for (int y : tests) {
        int n = P.cells[y].n, sy = P.cells[y].s;
        Eq eq; eq.name = cell_name(y);
        bool bad = false;
        for (int ci = 0; ci < nV; ++ci) {
            int x = vars[ci];
            int nx = P.cells[x].n, sx = P.cells[x].s;
            if (sx >= sy) continue;
            int d = (n == 199 && nx == 200) ? 0 : (n == 201 && nx == 200) ? 2 : (n == 201 && nx == 202) ? 0 : -1;
            if (d < 0) continue;
            auto [ok, r] = get_entry(x, y, d);
            if (!ok) { bad = true; break; }
            if (!r.empty()) eq.full.emplace_back(ci, r);
        }
        if (!bad && !eq.full.empty()) eqs.push_back(std::move(eq));
    }
    std::cout << "\nKept " << eqs.size() << " eqs (nVars=" << nV << ")" << std::endl;

    auto run_sym = [&](const std::string& label, int mode) {
        // mode 0: W17 free; mode 1: W17[1]=W17[2], W17[4]=0; mode 2: W17[1]=W17[2]=W17[4]=0
        std::vector<Eq> local = eqs;
        if (mode >= 1) {
            Eq e1; e1.name = "NORM(W17[1]=W17[2])";
            e1.full = {{c_w1, {0}}, {c_w2, {0}}};
            local.push_back(e1);
            Eq e2; e2.name = "NORM(W17[4]=0)";
            e2.full = {{c_w4, {0}}};
            local.push_back(e2);
        }
        if (mode == 2) {
            Eq e3; e3.name = "DIAG(W17[1]=0)";
            e3.full = {{c_w1, {0}}};
            local.push_back(e3);
        }
        // Build sparse (ci, var_id) elimination, dropping X19[1], X19[16]
        // Keep ALL eqs with <= 300 terms, ALSO do pure-only!
        auto do_elim = [&](bool pure_only) {
            std::map<std::pair<int, Id>, int> pair_col;
            std::vector<int> used;
            std::vector<std::vector<int>> rows;
            for (int i = 0; i < (int)local.size(); ++i) {
                bool nc = false; int tc = 0;
                for (auto& [ci, r] : local[i].full) {
                    if (ci == c_x1 || ci == c_x16) continue;
                    if (!is_one(r)) nc = true;
                    tc += (int)r.size();
                }
                if (pure_only && nc) continue;
                if (!pure_only && tc > 300) continue;
                std::vector<int> srow;
                for (auto& [ci, r] : local[i].full) {
                    if (ci == c_x1 || ci == c_x16) continue;
                    for (Id v : r) {
                        auto key = std::make_pair(ci, v);
                        auto it = pair_col.find(key);
                        int id = (it == pair_col.end()) ? (pair_col[key] = (int)pair_col.size()) : it->second;
                        srow.push_back(id);
                    }
                }
                std::sort(srow.begin(), srow.end());
                std::vector<int> clean;
                for (int x : srow) { if (!clean.empty() && clean.back() == x) clean.pop_back(); else clean.push_back(x); }
                if (!clean.empty()) { used.push_back(i); rows.push_back(std::move(clean)); }
            }
            int nP = (int)pair_col.size();
            auto it_t = pair_col.find({c_x8, 0});
            int tcol = (it_t == pair_col.end() ? -1 : it_t->second);
            std::vector<int> prio(nP, 0);
            for (auto& [kv, id] : pair_col) {
                if (kv.second != 0) prio[id] = 0;
                else if (kv.first == c_x8) prio[id] = 3;
                else if (kv.first == c_x2 || kv.first == c_x4) prio[id] = 2;
                else prio[id] = 1;
            }
            std::vector<int> ord(nP); std::iota(ord.begin(), ord.end(), 0);
            std::sort(ord.begin(), ord.end(), [&](int a, int b) { return prio[a] != prio[b] ? prio[a] < prio[b] : a < b; });
            std::vector<int> rk(nP); for (int r = 0; r < nP; ++r) rk[ord[r]] = r;
            auto xor_v = [](const std::vector<int>& a, const std::vector<int>& b) {
                std::vector<int> res; size_t i = 0, j = 0;
                while (i < a.size() && j < b.size()) {
                    if (a[i] < b[j]) res.push_back(a[i++]);
                    else if (b[j] < a[i]) res.push_back(b[j++]);
                    else { ++i; ++j; }
                }
                while (i < a.size()) res.push_back(a[i++]);
                while (j < b.size()) res.push_back(b[j++]);
                return res;
            };
            std::map<int, std::pair<std::vector<int>, std::bitset<128>>> basis;
            for (int k = 0; k < (int)rows.size(); ++k) {
                std::vector<int> r; for (int id : rows[k]) r.push_back(rk[id]);
                std::sort(r.begin(), r.end());
                std::bitset<128> prov; if (k < 128) prov.set(k);
                while (!r.empty()) {
                    int p = r.front();
                    auto it = basis.find(p);
                    if (it == basis.end()) { basis[p] = {std::move(r), prov}; break; }
                    r = xor_v(r, it->second.first);
                    prov ^= it->second.second;
                }
            }
            std::cout << "  [" << label << (pure_only ? " PURE" : " SYM") << "] eqs=" << used.size() << " cols=" << nP << ": ";
            if (tcol != -1 && basis.count(rk[tcol])) {
                std::cout << "BOOM!! X19[8]=0!! Prov:";
                auto& prov = basis[rk[tcol]].second;
                for (int k = 0; k < std::min((int)used.size(), 128); ++k)
                    if (prov.test(k)) std::cout << " " << local[used[k]].name;
                std::cout << std::endl;
            } else {
                std::cout << "not forced." << std::endl;
            }
        };
        do_elim(true);
        do_elim(false);
    };
    std::cout << "\n=== 4. Running elimination ===" << std::endl;
    run_sym("A: W17 free", 0);
    run_sym("B: W17 in <3,8,16,32>", 1);
    run_sym("C: W17 in <8,16,32> (diag)", 2);
}
