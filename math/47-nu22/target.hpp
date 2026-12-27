// Complement the grade-22 Moore calculation with two raw cycle tests
// ending at 23, and the obstruction from an arbitrary start at D16.
void check_nu22_target(const Computation& c) {
    auto bit=[](int i){return 1u<<P.cells[i].i;};
    const Row zero{}, one{0};
    int z=P.index(187,23,2), w=P.index(187,23,1);
    for (int i:P.group[188][21]) {
        assert(!order.height[i][z]);
        assert(c.scalar(i,w)==(bit(i)==1 ? one : zero));
    }
    for (int i:P.group[188][20]) {
        assert(order.height[i][z]<=1);
        assert(c.scalar(i,z)==((bit(i)&9) ? one : zero));
    }
    // A partial lift through 21 from D16 can reach the bit-8 output
    // only along the direct edge from D17[1].
    int f=P.index(203,22,3), k=P.index(204,17,0);
    for (int s=16; s<22; ++s) for (int i:P.group[204][s]) {
        if (i==k) assert(order.height[i][f]<=1);
        else assert(!order.height[i][f]);
    }
    cout << "PASS raw cycles in stem 188 and the unique possible input to V22[8]" << endl;
}
