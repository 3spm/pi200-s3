// Signed projections for the eta preimage of S(196,24)[4].
void check(const Computation& c) {
    const Row one{0};
    auto at=[](int n,int s,Id m){return P.index(n,s,countr_zero(m));};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto direct=[&](int x,int y){
        assert(order.height[x][y]<=1);
        Row r;
        if (!order.height[x][y]) return r;
        int d=P.degree(x,y);
        assert(d==0 || d==2);
        for (const auto& [op,q]:c.operation(x,y)) {
            assert(op==alg.base[d]);
            plus_in(r,c.equations.reduce(q));
        }
        return r;
    };
    auto test=[&](int n,int s,Id mask,int t,Id out,Id expected){
        for(int x:P.group[n][s]) if(bit(x)&mask)
            for(int y:P.group[n-1][t]) if(bit(y)&out)
                assert(direct(x,y)==((bit(y)&expected)?one:Row{}));
    };
    auto d2=[&](int n,int s,vector<Id> cols){
        assert(P.group[n][s].size()==cols.size());
        for(int x:P.group[n][s]) test(n,s,bit(x),s+2,~0u,cols[P.cells[x].i]);
    };
    // Late corrections and normalization of the degree-30 symbol.
    test(195,26,2,28,~0u,16);
    d2(194,29,{4,32,0});
    test(195,27,4,29,~0u,4);
    d2(194,30,{0,1,0,0,6,0,0,16,0});
    test(195,28,1,30,~0u,8);
    test(195,28,8,30,~0u,256);
    test(195,27,8,29,~0u,0);
    test(195,27,8,30,~0u,96);
    test(194,30,4+32+64,34,8,8);
    test(194,30,~Id(4+32+64),34,8,0);
    for(int s=31;s<=33;++s) test(194,s,~0u,34,8,0);
    cout<<"PASS S(194,30) symbol in span of 1,68 modulo second and third images"<<endl;
    d2(194,28,{0,8,0,0,0});
    int X=at(195,23,1), B=at(195,24,4), C=at(195,25,2), E=at(195,25,1),
        J=at(195,21,2), A=at(195,23,8), K=at(197,22,1);
    int p=at(194,26,4),r=at(194,27,4),s=at(194,27,16),
        w=at(194,28,1),i=at(194,28,4),j=at(194,28,8),L=at(194,30,4);
    auto antichain=[&](const vector<int>& inputs,const vector<int>& outputs) {
        for(int x:inputs) for(int y:inputs) assert(!order.height[x][y]);
        for(int y:outputs) {
            for(int x:inputs) assert(!order.height[y][x] && order.height[x][y]<=1);
            for(int x:outputs) assert(!order.height[x][y]);
        }
    };
    // Use two separate prescriptions through 27. On the first, test
    // only bits 1 and 4 at 28 and on the second test every bit.
    vector<int> main{X,B,C,E}, extra{J,A}, all{X,B,C,E,J,A,K};
    for (const auto& inputs:{main,extra}) {
        vector<int> outputs{L};
        for(int t=22;t<=28;++t) for(int y:P.group[194][t]) {
            if(t==28 && inputs==main && y!=w && y!=i) continue;
            if(any_of(inputs.begin(),inputs.end(),[&](int x){return order.height[x][y];}))
                outputs.push_back(y);
            if(inputs==main) {
                assert(direct(B,y)==(y==s?one:Row{}));
                assert(direct(C,y)==(y==r?one:Row{}));
                assert(direct(E,y)==(y==w||y==i?one:Row{}));
                if(y!=s && y!=r && y!=w && y!=i) assert(direct(X,y).empty());
            } else {
                assert(direct(A,y)==(y==p?one:Row{}));
                if(y!=p) assert(direct(J,y)==(y==j?one:Row{}));
            }
        }
        antichain(inputs,outputs);
    }
    assert(direct(X,w)==direct(X,i));
    assert(direct(J,L).empty() && direct(A,L).empty());
    for(int t=26;t<=29;++t) for(int x:P.group[195][t]) assert(!order.height[x][L]);
    cout<<"PASS two lifts through 27 with control of bits 1,4,8 at 28"<<endl;

    // Substitute the three corrections into the scalar on L. Reduce
    // the signed relation, then distribute any product containing
    // an abbreviation of a long sum in the Boolean coefficient ring.
    // Raise the limit for this final check so that distributing a
    // product by a 17-term sum does not abbreviate the sum again.
    ring.product_limit=1000;
    Row q=direct(X,L);
    for (auto [x,y]:{pair{B,s},pair{C,r},pair{E,w}})
        plus_in(q,ring.product(direct(X,y),direct(x,L)));
    Row residual=c.equations.reduce(q);
    unordered_map<Id,const Row*> aliases;
    for(const auto& [row,k]:ring.aliases) aliases.emplace(k,&row);
    Row expanded;
    for(Id k:residual) {
        Row term=one;
        Row factors=ring.monomials().at(k);
        for(Id h:factors)
            term=ring.product(term,aliases.count(h)?*aliases.at(h):Row{h});
        plus_in(expanded,term);
    }
    assert(expanded.empty());
    cout<<"PASS corrected scalar at S(194,30)[4] vanishes after distributing aliases"<<endl;

    // Relative eta precomposition. The auxiliary K subtracts the
    // second boundary on 1. The additional test at 25 is isolated.
    int U=at(196,24,1),V=at(196,24,4),Z=at(196,25,2);
    vector<int> outputs;
    for(int t=22;t<=24;++t) for(int y:P.group[196][t]) {
        if(any_of(all.begin(),all.end(),[&](int x){return order.height[x][y];}))
            outputs.push_back(y);
        for(int x:all) if(x!=J || y!=U)
            assert(direct(x,y)==((x==X && y==V)||(x==K && y==U)?one:Row{}));
    }
    antichain(all,outputs);
    for(int x:all) assert(!order.height[x][Z]);
    for(int y:{at(196,23,4),Z}) for(int n:{195,196,197})
        for(int t=(n==196?22:20);t<P.cells[y].s;++t)
            for(int x:P.group[n][t]) assert(!order.height[x][y]);
    cout<<"PASS relative eta product on S(196,24)[4], no contribution at S(196,25)[2]"<<endl;
    // The possible ninth source. Use the same reduction and basis as above.
    {
        int A=at(196,25,2), B=at(196,26,4), C=at(196,26,16),
            D=at(196,27,2), E=at(196,28,1);
        int L=at(195,32,1), a=at(195,29,32), b=at(195,30,4);
        vector<int> I{A,B,C,D,E}, O{L};
        for(int t=26;t<=30;++t) for(int y:P.group[195][t]) {
            if(any_of(I.begin(),I.end(),[&](int x){return order.height[x][y];}))
                O.push_back(y);
            for(int x:I){
                Row expected;
                if(y==at(195,29,16) && (x==A || x==B)) expected=one;
                if(y==at(195,30,2) && (x==A || x==E)) expected=one;
                if(y==a || y==at(195,30,8)){
                    if(x==A)expected=direct(A,a);
                    if(x==D)expected=one;
                }
                if(y==b){
                    if(x==A)expected=direct(A,b);
                    if(x==C)expected=one;
                }
                assert(direct(x,y)==expected);
            }
        }
        antichain(I,O);
        for(int t=29;t<=31;++t) for(int x:P.group[196][t])
            assert(!order.height[x][L]);
        Row sum=direct(A,L);
        for(int x:{B,E}) plus_in(sum,direct(x,L));
        plus_in(sum,ring.product(direct(A,b),direct(C,L)));
        plus_in(sum,ring.product(direct(A,a),direct(D,L)));
        // Substitute pivot equations separately into the factors
        // of each already reduced term and distribute. A pivot for
        // the product as a whole is not needed here.
        Row check;
        for(Id k:sum) {
            Row term=one;
            Row factors=ring.monomials().at(k);
            for(Id j:factors)term=ring.product(term,c.equations.reduce({j}));
            plus_in(check,term);
        }
        assert(check.empty());
        cout<<"PASS S(196,25)[2] through 30 and corrected bit 1 at S(195,32)"<<endl;
        d2(195,31,{2,0,0,8});
        test(196,29,4,31,~0u,2);
        test(196,29,8,31,~0u,4);
        d2(195,32,{0,2,0,0});
        test(196,30,1,32,~0u,4);
        for(int t=32;t<=35;++t)for(int x:P.group[195][t])
            assert(direct(x,at(194,36,16))==(x==at(195,32,8)?one:Row{}));
        int R=at(196,29,1);
        Row e=direct(R,at(195,33,1));
        for(int t=33;t<=35;++t)for(int x:P.group[195][t]){
            Row p;
            if(x==at(195,33,1))p=one;
            if(x==at(195,33,2))p=e;
            assert(direct(x,at(194,36,1))==p);
        }
        for(int t:{31,32})test(196,29,1,t,~0u,0);
        test(196,29,1,33,2,2);
        cout<<"PASS remaining corrections for S(196,25)[2] through 33"<<endl;
    }
}
