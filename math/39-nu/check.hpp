// Additional scalar tests on the same signed system as the grade-13 proof.
void check_nu(const Computation& c) {
    auto clean = [&](int x, int y) {
        assert(order.height[x][y] <= 2);
        int n = P.cells[x].n;
        c.middle(x,y,n-1,n,[&](int z) {
            assert(order.height[x][z] == 1 && order.height[z][y] == 1);
            if (P.cells[z].n == n-1) assert(c.scalar(x,z).empty());
            else assert(c.scalar(z,y).empty());
        });
    };
    for (int s=15; s<=18; ++s) {
        for (int x : P.group[204][s]) {
            for (int y : P.group[203][s+2]) assert(!order.height[x][y]);
            if (s == 15) {
                for (int y : P.group[203][18]) {
                    clean(x,y);
                    Row expected;
                    int i = P.cells[x].i, j = P.cells[y].i;
                    if (i == 0 && j == 3)
                        expected = {ring.variable(30,1011), ring.variable(30,1012)};
                    if (i == 1 && j == 2) expected = {0};
                    normalize(expected);
                    assert(c.scalar(x,y) == c.equations.reduce(expected));
                }
                // The preceding columns rule out these two input bits.
                if (P.cells[x].i < 2) continue;
            }
            for (int j : {0,2}) {
                int y = P.index(203,20,j);
                clean(x,y);
                for (int p=0; p<=s-15; ++p) assert(c.scalar(x,y,p).empty());
            }
        }
    }
    cout << "PASS D15 third columns and V20 tests 1 and 4" << endl;

    // Adjoining the other three inputs with bits 1,2 clear preserves
    // the identity linking the grade-16 and grade-18 tests in §33.
    for (int i : {2,4,5}) {
        int x = P.index(200,13,i);
        for (int u : P.group[200][14]) assert(!order.height[x][u]);
        for (int y : {P.index(199,16,8), P.index(199,18,4)}) {
            clean(x,y);
            assert(c.scalar(x,y).empty());
        }
    }
    cout << "PASS X13[4,16,32] do not change the two scalar tests" << endl;
}
