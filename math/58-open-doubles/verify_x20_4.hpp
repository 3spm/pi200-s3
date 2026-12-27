#include <iostream>
#include <sstream>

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

void check(const Computation& c) {
    auto X = [](int s, Id b) { return P.index(200, s, countr_zero(b)); };
    auto Y = [](int s, Id b) { return P.index(199, s, countr_zero(b)); };
    auto bit = [](int x) { return 1u << P.cells[x].i; };
    const Row one{0}, zero{};

    // 1. Strictly verify the common-correction hypotheses and exact scalar sums for:
    //    T = {Y23[1], Y24[4], Y24[8], Y25[2], Y25[4], Y26[1], Y27[4]}
    //    with initial inputs restricted to X19[1, 2, 4, 8] (omitting X19[16]=0 by sigma12).
    const std::vector<int> T{Y(23,1), Y(24,4), Y(24,8), Y(25,2), Y(25,4), Y(26,1), Y(27,4)};
    for (int a : T) for (int b : T) assert(!order.height[a][b]);

    std::vector<int> S;
    for (int s = 19; s < 27; ++s) {
        for (int x : P.group[200][s]) {
            if (s == 19 && x == X(19, 16)) continue;
            bool used = false;
            for (int y : T) {
                if (s >= P.cells[y].s) continue;
                assert(order.height[x][y] <= 1);
                if (order.height[x][y]) used = true;
            }
            if (used) S.push_back(x);
        }
    }
    for (int a : S) for (int b : S) assert(!order.height[a][b]);

    std::cout << "=== 1. Verified antichain S (" << S.size() << " cells) -> T (7 cells) ===" << std::endl;
    std::cout << "S:";
    for (int x : S) std::cout << " X" << P.cells[x].s << "[" << bit(x) << "]";
    std::cout << std::endl;

    // Verify exact sum Y24[4] + Y24[8] + Y25[2] + Y25[4] + Y27[4] = X19[8] + X20[4]
    const std::vector<int> sub5{Y(24,4), Y(24,8), Y(25,2), Y(25,4), Y(27,4)};
    for (int x : S) {
        Row sum;
        for (int y : sub5) {
            if (P.cells[x].s >= P.cells[y].s) continue;
            if (order.height[x][y]) plus_in(sum, c.scalar(x, y));
        }
        Row exp = (x == X(19, 8) || x == X(20, 4)) ? one : zero;
        assert(sum == exp);
    }
    std::cout << "PASS exact identity: Y24[4]+Y24[8]+Y25[2]+Y25[4]+Y27[4] = x19,8 + x20,4" << std::endl;

    // Verify the other 4 exact pure identities (for x19,16 = 0, arbitrary x19,1,2,4,8):
    auto check_sum = [&](const std::string& label, const std::vector<int>& ys, const std::vector<int>& xs) {
        for (int x : S) {
            Row sum;
            for (int y : ys) {
                if (P.cells[x].s >= P.cells[y].s || !order.height[x][y]) continue;
                plus_in(sum, c.scalar(x, y));
            }
            bool hit = std::find(xs.begin(), xs.end(), x) != xs.end();
            assert(sum == (hit ? one : zero));
        }
        std::cout << "PASS " << label << std::endl;
    };
    check_sum("Y23[1]+Y25[2] = x19,1 + x20,1", {Y(23,1), Y(25,2)}, {X(19,1), X(20,1)});
    check_sum("Y24[8]+Y25[4] = x20,2", {Y(24,8), Y(25,4)}, {X(20,2)});
    check_sum("Y23[1]+Y24[4]+Y24[8]+Y25[4] = x22,2", {Y(23,1), Y(24,4), Y(24,8), Y(25,4)}, {X(22,2)});
    check_sum("Y23[1]+Y24[8]+Y25[4] = x19,8 + x21,2 + x21,16", {Y(23,1), Y(24,8), Y(25,4)}, {X(19,8), X(21,2), X(21,16)});
    check_sum("Y26[1] = x19,8 + x21,2 + x21,16", {Y(26,1)}, {X(19,8), X(21,2), X(21,16)});
    check_sum("Y25[4] = x19,1 + x21,1 + x21,2 + x21,4 + x21,16", {Y(25,4)}, {X(19,1), X(21,1), X(21,2), X(21,4), X(21,16)});

    // Also check the exact full matrix for S -> T so we can double-check X19[16] isn't missing from any comment
    std::cout << "Also check X19[16] on sub5:";
    Row s16;
    for (int y : sub5) {
        if (order.height[X(19,16)][y] == 1) plus_in(s16, c.scalar(X(19,16), y));
        else if (order.height[X(19,16)][y] > 1) std::cout << " h>1@" << P.cells[y].s;
    }
    std::cout << " sum=" << fmt_row(s16) << std::endl;

    // 2. Check nu^2 (d=7, stem 206) from X19[8] to U(206, 20..26) — remember 2*nu^2 = 0!
    std::cout << "\n=== 2. Check d=7 (nu^2) from X19[2,4,8] to U(206, 20..26) ===" << std::endl;
    for (int s = 20; s <= 26; ++s) {
        int g = s - 19;
        if (g > max_gap) continue;
        for (int y : P.group[206][s]) {
            bool any = false;
            std::ostringstream os;
            os << "  U(206," << s << ")[" << bit(y) << "]:";
            for (Id bx : {2u, 4u, 8u}) {
                int x = X(19, bx);
                int h = order.height[x][y];
                if (!h) continue;
                if (g == 1) {
                    for (auto [j, v] : P.cells[x].out)
                        if (j == y && (v & 1)) { any = true; os << " X19[" << bx << "]=PRIM"; }
                } else if (h > 1) {
                    any = true; os << " X19[" << bx << "]=h" << h;
                } else if (7 <= c.stored_width(g)) {
                    for (auto& [a, r] : c.operation(x, y))
                        if (alg.degree[a] == 7) {
                            Row rr = c.equations.reduce(r);
                            if (!rr.empty()) { any = true; os << " X19[" << bx << "](a" << a << ")=" << fmt_row(rr); }
                        }
                }
            }
            if (any) std::cout << os.str() << std::endl;
        }
    }
    // 3. Also check X19[8] -> U(201, 22) (eta) and U(200, 23..25) (2) for any Z20..22/W20..22 boundaries — already done.
    //    Check exact Z20[1..16] -> X23[2] and Z21..22 -> X25[4] (for 2*X19[8]=0 check):
    std::cout << "\n=== 3. Check 2*x19,8 targets X23[2] and X25[4] ===" << std::endl;
    for (int y : {X(23,2), X(25,4)}) {
        std::cout << "  X" << P.cells[y].s << "[" << bit(y) << "]:";
        for (int t = 19; t < P.cells[y].s; ++t) {
            for (int x : P.group[200][t]) {
                if (t == P.cells[y].s - 1 || order.height[x][y] != 1) continue;
                for (auto& [a, r] : c.operation(x, y))
                    if (a == alg.base[1]) {
                        Row rr = c.equations.reduce(r);
                        if (!rr.empty()) std::cout << " X" << t << "[" << bit(x) << "]=" << fmt_row(rr);
                    }
            }
        }
        std::cout << std::endl;
    }
    std::cout << "=== 4. Check X20[4] = X19[8] -> Y26[4,16,32] and Y27[1,2,4,8] (summary) ===" << std::endl;
    for (int y : {Y(27,4), Y(27,8)}) {
        std::cout << "  Y" << P.cells[y].s << "[" << bit(y) << "]:";
        for (int x : S)
            if (P.cells[x].s < P.cells[y].s && order.height[x][y])
                std::cout << " X" << P.cells[x].s << "[" << bit(x) << "]=" << fmt_row(c.scalar(x, y));
        std::cout << std::endl;
    }
}
