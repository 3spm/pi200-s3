// All masks in this file are in the ordered minimal basis.
// Tests on an output are dot products. Row{} means zero, Row{0} means one.
using Block = vector<int>;
const Block& cells(int n, int s) { return P.group[n][s]; }

void direct(const Block& a, const Block& b, int bound=1) {
    for (int x : a) for (int y : b)
        assert(order.height[x][y]<=bound);
}

// Compute the raw scalar matrix entry on a sum of inputs and a test
// functional. Only direct intervals (or absent arrows) are used.
Row value(const Computation& c, int n, int s, Id input, int gap, Id test) {
    Row result;
    bits(input,[&](int i) {
        bits(test,[&](int j) {
            int x=P.index(n,s,i), y=P.index(n-1,s+gap,j);
            assert(order.height[x][y]<=1);
            plus_in(result,c.scalar(x,y));
        });
    });
    return result;
}

void column(const Computation& c, int n, int s, Id input, int gap, Id target) {
    assert(target < (1u<<cells(n-1,s+gap).size()));
    for (int y : cells(n-1,s+gap)) {
        Id test=1u<<P.cells[y].i;
        assert(value(c,n,s,input,gap,test)==((target&test) ? Row{0} : Row{}));
    }
}

void check(const Computation& c) {
    for (auto [n,s,dim] : vector<array<int,3>>{
             {201,33,6},{201,34,6},{201,35,9},{200,35,7},{200,36,7},
             {200,37,6},{200,38,7},{199,39,8},{199,40,8}})
        assert(cells(n,s).size()==size_t(dim));

    // Record every second column and check the third-page bases by
    // enumerating the kernel and image in dimension six.
    auto second=[&](int n,int s,vector<Id> cols) {
        assert(cells(n,s).size()==cols.size());
        for (int i=0; i<int(cols.size()); ++i) column(c,n,s,1u<<i,2,cols[i]);
        return cols;
    };
    second(201,33,{74,2,72,8,8,0});
    second(201,34,{4,0,16,0,0,0});
    auto in=second(201,35,{0,0,18,0,4,0,0,0,0});
    auto out=second(200,37,{108,32,0,32,32,0});
    second(200,38,{0,2,2,48,16,0,0});
    auto apply=[](const vector<Id>& a, Id mask) {
        Id result=0;
        bits(mask,[&](int i){ result ^= a.at(i); });
        return result;
    };
    unordered_set<Id> image, kernel, span;
    for (Id m=0; m<(1u<<in.size()); ++m) image.insert(apply(in,m));
    for (Id m=0; m<(1u<<out.size()); ++m) if (!apply(out,m)) kernel.insert(m);
    assert(image==unordered_set<Id>({0,4,18,22}));
    for (Id v : image) for (Id w : {0,10,32,42}) span.insert(v^w);
    assert(kernel==span && kernel.size()==16);
    cout << "PASS E3(X37) = <[10],[32]> modulo <4,18>" << endl;

    // At X37 the outgoing third symbol on 10 has bit 64.
    // On 32 it is 32, already a second boundary.
    direct(cells(200,37),cells(200,38),0);
    direct(cells(199,39),cells(199,40),0);
    direct(cells(200,37),cells(199,40));
    direct(cells(200,38),{P.index(199,40,6)},0);
    assert(value(c,200,37,10,3,64)==Row{0});
    column(c,200,37,32,3,32);

    // All third columns on the kernel in Z34 lie in <4,18>.
    direct(cells(201,34),cells(201,35),0);
    direct(cells(200,36),cells(200,37),0);
    direct(cells(201,34),cells(200,37));
    for (Id x : {2,8,16,32}) for (Id test : {1,8,18,32})
        assert(value(c,201,34,x,3,test).empty());
    cout << "PASS E4(X37) = <[32]>" << endl;

    // The two input grades and the two output grades give one direct
    // matrix after restriction to the selected tests. No Z35 cell reaches
    // the last test. In particular the same Z34 coordinates work twice.
    int bit=P.index(200,37,5);
    direct(cells(201,33),cells(201,34),0);
    direct(cells(201,35),{bit},0);
    for (int s : {33,34}) {
        direct(cells(201,s),cells(200,36));
        direct(cells(201,s),{bit});
    }
    column(c,201,33,7,2,0);
    Row q=value(c,201,33,7,3,16);
    for (Id test : {1,2,4,8,32,64})
        assert(value(c,201,33,7,3,test)==(test==4 ? Row{0} : Row{}));
    for (Id x : {1,2,4,8,16,32})
        assert(value(c,201,34,x,3,32)==(x==4 ? Row{0} : Row{}));
    plus_in(q,value(c,201,33,7,4,32));
    assert(q==Row{0});
    cout << "PASS X36 = (1+u1)*4 + (q+u4)*16, [32] X37 = 1+q+u4" << endl;
    cout << "PASS d4 Z33[7] = [32], E5(X37) = 0" << endl;
}
