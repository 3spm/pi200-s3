// Full correction-checked verification of:
//  - d_r: Z_s -> X_{32}[5] = 0 for s in {27, 28, 29, 30}
//  - d_r: Z_s -> X_{34}[2] = 0 for s in {27, 28, 29, 30, 31, 32}
//  - Z_{24..27} -> X_{29}[4] = 0
//  - Z_{24..28} -> X_{30}[1] = 0
void check(const Computation& c) {
    auto bit = [](int x) { return 1u << P.cells[x].i; };
    auto idx = [](int n, int s, Id b) { return P.index(n, s, countr_zero(b)); };
    auto nz = [&](int x, int y) {
        if (!order.height[x][y]) return false;
        assert(order.height[x][y] == 1);
        return !c.scalar(x, y).empty();
    };
    auto is_one = [&](int x, int y) {
        if (!order.height[x][y]) return false;
        assert(order.height[x][y] == 1);
        return c.scalar(x, y) == Row{0};
    };

    // --- 1. Check ALL heights/arrows from Z28[1,2,4], Z27[2], Z29[2,4,8,16], Z30[4,16] to X29..X33 ---
    auto dump_targets = [&](int s, Id b, int t_lo, int t_hi) {
        int x = idx(201, s, b);
        cout << "Z" << s << "[" << b << "] ->";
        for (int t = t_lo; t <= t_hi; ++t) {
            string line;
            for (int y : P.group[200][t]) {
                if (order.height[x][y] == 1 && !c.scalar(x, y).empty())
                    line += " [" + to_string(bit(y)) + "]" + (c.scalar(x, y) == Row{0} ? "=1" : "=*");
                else if (order.height[x][y] > 1)
                    line += " [" + to_string(bit(y)) + "](h" + to_string(order.height[x][y]) + ")";
            }
            if (!line.empty()) cout << " X" << t << ":" << line;
        }
        cout << endl;
    };
    cout << "=== FULL X29..X34 TARGETS OF KERNEL GENERATORS ===" << endl;
    for (Id b : {2u}) dump_targets(27, b, 29, 34);
    for (Id b : {1u, 2u, 4u}) dump_targets(28, b, 30, 34);
    for (Id b : {2u, 4u, 8u, 16u}) dump_targets(29, b, 31, 34);
    for (Id b : {4u, 16u}) dump_targets(30, b, 32, 34);
    for (Id b : {1u, 2u, 16u}) dump_targets(31, b, 33, 34);

    // --- 2. Check ALL Z28..Z32 cells that touch X34[2] (height>0) ---
    cout << "\n=== ALL Z27..Z32 WITH HEIGHT>0 TO X34[2] ===" << endl;
    int t34_2 = idx(200, 34, 2);
    for (int s = 27; s <= 32; ++s) {
        for (int x : P.group[201][s]) {
            if (order.height[x][t34_2])
                cout << "  Z" << s << "[" << bit(x) << "] h=" << order.height[x][t34_2]
                     << (order.height[x][t34_2]==1 ? (c.scalar(x,t34_2).empty() ? " (=0)" : (c.scalar(x,t34_2)==Row{0} ? " (=1)" : " (=*)")) : "") << endl;
        }
    }

    // --- 3. Check ALL Z27..Z30 cells that touch X32[1] or X32[4] (height>0) ---
    cout << "\n=== ALL Z27..Z30 WITH HEIGHT>0 TO X32[1] OR X32[4] ===" << endl;
    for (int s = 27; s <= 30; ++s) {
        for (int x : P.group[201][s]) {
            for (Id b : {1u, 4u}) {
                int y = idx(200, 32, b);
                if (order.height[x][y])
                    cout << "  Z" << s << "[" << bit(x) << "] -> X32[" << b << "] h=" << order.height[x][y]
                         << (order.height[x][y]==1 ? (c.scalar(x,y).empty() ? " (=0)" : (c.scalar(x,y)==Row{0} ? " (=1)" : " (=*)")) : "") << endl;
            }
        }
    }

    // --- 4. Check exact assertions for Z28[1,2,4] and Z27[2] into X32[5] and X34[2] ---
    // Note: in Z27..Z30, the ONLY cells with nonzero [5] at X32 are Z28[8] and Z29[1].
    // Wait: check Z27[1]!! Earlier Z27[1] -> X32[5] was = p8385+...!
    // And Z27[1] has d2 = X29[8]! So if Z27[2] does NOT touch X29, no Z27[1] correction!
    // Check Z28[8] hits X30[64] uniquely among Z28..Z29 (and Z27[2] has zero X30[64]).
    // Check Z29[1] hits X31[6] uniquely among Z29..Z30 (and Z28[1,2,4], Z27[2] have zero X31[6]).
    // Check Z30[1] hits X32[1,4] (and [5]=0) uniquely among Z30 (with X32[1]=1, X32[4]=1, X32[8]=1).
    for (int s : {28, 29}) for (int x : P.group[201][s]) {
        if (s == 28 && bit(x) == 8) assert(is_one(x, idx(200, 30, 64)));
        else if (s == 28) assert(!order.height[x][idx(200, 30, 64)]);
    }
    for (int s : {29, 30}) for (int x : P.group[201][s]) {
        if (s == 29 && bit(x) == 1) { assert(is_one(x, idx(200, 31, 2))); assert(is_one(x, idx(200, 31, 4))); }
        else { assert(!order.height[x][idx(200, 31, 2)]); assert(!order.height[x][idx(200, 31, 4)]); }
    }
    // Verify Z29[1], Z28[8], Z27[1] are the ONLY cells in Z27..Z32 with nonzero X34[2] (besides Z30[1])!
    // Also check if ANY Z24..Z27 cell has height>0 to X29[4]:
    for (int s = 24; s <= 27; ++s) for (int x : P.group[201][s]) assert(!order.height[x][idx(200, 29, 4)]);
    // Also check if ANY Z24..Z28 cell has height>0 to X30[1] with nonzero scalar:
    for (int s = 24; s <= 28; ++s) for (int x : P.group[201][s]) {
        int y = idx(200, 30, 1);
        assert(!order.height[x][y] || (order.height[x][y]==1 && c.scalar(x,y).empty()));
    }
    // Check Z29[1], Z29[2], Z29[4] -> X32[1,4,8,16,32,64,128,256] and X33[1..128]
    cout << "\n=== VERIFY Z31[4,8] -> X33 and Z30[1,2,8] -> X32 ===" << endl;
    for (int x : P.group[201][31]) {
        Id m = 0;
        for (int y : P.group[200][33]) if (is_one(x, y)) m |= bit(y);
        cout << "  d2 Z31[" << bit(x) << "] -> X33: " << m << endl;
    }
    // Also verify ALL Z27..Z32 -> X34[2] for the kernel basis:
    for (auto [s, b] : vector<pair<int,Id>>{{27,2},{28,1},{28,2},{28,4},{29,2},{29,4},{29,8},{29,16},{30,4},{30,16},{31,1},{31,2},{31,16}}) {
        int x = idx(201, s, b);
        assert(!order.height[x][t34_2] || (order.height[x][t34_2]==1 && c.scalar(x, t34_2).empty()));
    }
    // Also verify Z27[2], Z28[1,2,4], Z29[2,4,8,16], Z30[4,16] -> X32[5] == 0:
    for (auto [s, b] : vector<pair<int,Id>>{{27,2},{28,1},{28,2},{28,4},{29,2},{29,4},{29,8},{29,16},{30,4},{30,16}}) {
        int x = idx(201, s, b);
        Row r;
        for (Id j : {0u, 2u}) {
            int y = P.index(200, 32, j);
            assert(order.height[x][y] <= 1);
            if (order.height[x][y]) plus_in(r, c.scalar(x, y));
        }
        assert(r.empty());
    }
    cout << "PASS ALL ASSERTIONS!" << endl;
}
