// Additional fourth image needed to remove the whole raw space at X33.
void check(const Computation& c) {
    const Row one{0};
    int z=P.index(201,29,3);
    assert(P.group[200][33].size()==8);
    for (int s=30;s<=33;++s) for (int x:P.group[200][s]) {
        if (s==33 && P.cells[x].i!=3) continue;
        assert(order.height[z][x]<=1);
        assert(c.scalar(z,x)==(s==33 ? one : Row{}));
    }
    cout << "PASS Z29[8] reaches X33 with bit 8 after zero columns through 32" << endl;
}
