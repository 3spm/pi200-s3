// Stable Moore cone on degrees 194,195 and the cell in degree 197.
// Use exactly the signed calculation of moore.py.
void check(const Computation& c) {
    using List=vector<int>;
    const Row one{0},zero;
    auto cell=[](int n,int s,Id b){
        assert(has_single_bit(b));
        return P.index(n,s,countr_zero(b));
    };
    auto bit=[](int x){return Id(1)<<P.cells[x].i;};
    auto h=[](int x,int y){return order.height[x][y];};
    auto direct=[&](int x,int y,int k=0){
        assert(h(x,y)<=1);
        if (!h(x,y)) return Row{};
        int d=P.degree(x,y),g=P.gap(x,y);
        assert(d>=0 && g>=1 && g<=max_gap && d<=c.stored_width(g));
        assert(k>=0 && k<alg.count[d]);
        Row r;
        for (auto& [a,v]:c.operation(x,y))
            if (a==alg.base[d]+k) plus_in(r,c.equations.reduce(v));
        return r;
    };
    auto R=[&](int t,Id b){return cell(193,t,b);};
    auto B=[&](int t,Id b){return cell(194,t,b);};
    auto T=[&](int t,Id b){return cell(195,t,b);};
    auto X=[&](int t,Id b){return cell(196,t,b);};
    auto col=[&](int x,int n,int t,Id m,int k=0){
        assert((m>>P.group[n][t].size())==0);
        for(int y:P.group[n][t])
            assert(direct(x,y,k)==((bit(y)&m)?one:zero));
    };
    auto d2=[&](int n,int t,vector<Id> cols){
        assert(cols.size()==P.group[n][t].size());
        for(int x:P.group[n][t]) col(x,n-1,t+2,cols[P.cells[x].i]);
    };
    int U=B(24,1), V=B(26,2), W=B(27,1), C=T(25,2), E=T(25,1),
        J=T(21,2), A=T(23,8), K=cell(197,22,1);
    int L=B(30,4), M=R(33,1);
    List inputs{U,V,W,C,E,J,A,K},outputs{L};
    for(int x:inputs)for(int y:inputs)assert(!h(x,y));
    for(int n:{193,194,196}){
        int last=n==193?29:n==194?28:25;
        for(int s=21;s<=last;++s)for(int y:P.group[n][s])
            if(any_of(inputs.begin(),inputs.end(),[&](int x){return h(x,y);}))
                outputs.push_back(y);
    }
    for(int y:outputs){
        for(int z:outputs)assert(!h(y,z));
        for(int x:inputs)assert(!h(y,x) && h(x,y)<=1);
    }
    Row a=direct(U,R(29,32)),t=direct(U,B(28,1)),p=direct(J,B(26,4));
    Row q=direct(U,B(28,8)); plus_in(q,a);
    Row v=direct(J,X(24,1));
    for(int x:inputs)for(int y:outputs){
        if(y==L && (x==U || x==W || x==C || x==E))continue;
        Row expected;
        if(x==U){
            if(y==R(29,1)||y==B(27,4)||y==X(25,2))expected=one;
            if(y==R(29,32)||y==B(28,2))expected=a;
            if(y==B(28,1)||y==B(28,4))expected=t;
            if(y==B(28,8)){expected=a;plus_in(expected,q);}
        }
        if(x==V && (y==R(29,32)||y==B(28,2)||y==B(28,8)))expected=one;
        if(x==W && y==R(29,1))expected=one;
        if(x==C && y==B(27,4))expected=one;
        if(x==E && (y==B(28,1)||y==B(28,4)))expected=one;
        if(x==J){
            if(y==B(26,4)||y==X(25,4))expected=p;
            if(y==B(28,8))expected=one;
            if(y==X(24,1))expected=v;
        }
        if(x==A && (y==B(26,4)||y==X(25,4)))expected=one;
        if(x==K && y==X(24,1))expected=one;
        assert(direct(x,y,P.degree(x,y)==3)==expected);
    }
    // Presence checks, independent of the values of symbolic coefficients.
    for(auto [x,y]:{pair{U,R(29,1)},pair{V,R(29,32)},pair{U,B(27,4)},
        pair{E,B(28,1)},pair{E,B(28,4)},pair{V,B(28,2)},pair{V,B(28,8)},
        pair{A,B(26,4)},pair{K,X(24,1)},pair{U,X(25,2)},pair{A,X(25,4)}})
        assert(h(x,y)==1);
    for(int s=28;s<=29;++s)for(int x:P.group[194][s])assert(!h(x,L));
    for(int s=26;s<=29;++s)for(int x:P.group[195][s])assert(!h(x,L));
    cout<<"PASS simultaneous Moore input and null through 24, product mask 2 at 25"<<endl;

    // Raw obstruction kernels and the available changes to the lift.
    d2(193,30,{2,48,0,0});
    d2(193,31,{0,1,0,0,48,0});
    d2(193,32,{0,0,0,48,0});
    d2(193,33,{4,0,4,48});
    auto test=[&](int s,int t,Id output,Id mask){
        int y=cell(192,t,output);
        for(int u=s;u<t;++u)for(int x:P.group[193][u])
            assert(direct(x,y)==((u==s && (bit(x)&mask))?one:zero));
    };
    test(30,33,8,4);
    test(31,34,2,1);
    test(31,35,8,9);
    test(32,36,8,6);
    col(B(28,2),193,30,8);
    col(B(29,1),193,31,4);
    col(B(29,2),193,31,32);
    col(B(30,2),193,32,1);
    col(B(30,16),193,32,6);
    col(B(30,128),193,32,16);
    col(B(31,1),193,33,2);
    d2(194,29,{4,32,0});
    col(T(27,4),194,29,4);
    cout<<"PASS bottom through 32 and compatible Moore top through 29"<<endl;

    // The one nondirect scalar, all its intermediate cells, and the
    // independence of the residual test from grades at least 28.
    assert(h(U,M)==2 && h(V,M)<=1 && h(W,M)<=1);
    List middle;
    c.middle(U,M,left_stem,right_stem,[&](int z){
        assert(h(U,z)==1 && h(z,M)==1 && P.cells[z].n==193);
        assert(direct(U,z).empty());
        middle.push_back(z);
    });
    assert((middle==List{R(29,2),R(30,4)}));
    assert(!h(V,R(29,2)) && !h(W,R(29,2)));
    assert(!h(V,R(30,4)) && !h(W,R(30,4)));
    for(int s=28;s<=32;++s)for(int x:P.group[194][s])assert(!h(x,M));
    for(int x:{R(33,1),R(33,4)}){
        col(x,193,34,0);
        col(x,195,34,x==R(33,1)?1:2,1);
    }
    for(int x:P.group[194][33])col(x,195,34,0);
    cout<<"PASS residual test on R33[1], Moore product of R33[5] is T34[3]"<<endl;

    // Read the same r from eta F and the known d7 on T28[4].
    // The correction for T28[2] is independent of this projection.
    int D=X(23,1),H=X(24,8),G=X(25,1);
    List early{U,V,W,D,H,G}, tests;
    for(int s=23;s<=28;++s)for(int y:P.group[195][s]){
        if(y==T(28,2))continue;
        if(any_of(early.begin(),early.end(),[&](int x){return h(x,y);}))
            tests.push_back(y);
        for(int x:early){
            if((x==U && y==T(27,2)) ||
               (x==D && (y==T(26,4)||y==T(27,2)||y==T(28,4)))){
                assert(h(x,y)<=1);
                continue;
            }
            bool e=(x==U && (y==T(26,4)||y==T(27,1)))||
                   (x==D && y==T(27,1))||(x==H && y==T(26,4))||
                   (x==G && y==T(27,2));
            assert(direct(x,y)==(e?one:zero));
        }
    }
    for(int x:early)for(int y:early)assert(!h(x,y));
    for(int y:tests){
        for(int z:tests)assert(!h(y,z));
        for(int x:early)assert(!h(y,x));
    }
    // In the initial Moore upward closure only these extra bottom
    // cells are possible through 27. Neither reaches an eta test.
    for(int s=21;s<=27;++s)for(int y:P.group[194][s])
        for(int x:inputs)if(h(x,y)){
            assert(y==B(26,4)||y==B(27,4));
            for(int t=s+1;t<=28;++t)
                for(int z:P.group[195][t])assert(!h(y,z));
        }
    col(X(26,8),195,28,2);
    col(R(33,1),194,34,0); col(R(33,4),194,34,0);
    col(R(33,1),194,35,2); col(R(33,4),194,35,1);
    for(int x:P.group[193][34])col(x,194,35,0);
    cout<<"PASS eta F and hidden eta on R33[5], so r equals the fifth entry X23[1] to T28[4]"<<endl;

    // The scalar F9 is a free local variable in the *last linear solve*.
    // This is a limitation of this window, not a topological choice.
    assert(max_gap==9);
    Id u=ring.variable(100+9*max_gap,P.local(U,M,0));
    assert(c.scalar(U,M)==Row{u});
    for(auto [x,y]:{pair{U,L},pair{W,L},pair{C,L},pair{E,L},pair{V,M},
                     pair{W,M},pair{U,R(29,32)},pair{U,B(28,1)}})
        for(Id k:direct(x,y))assert(k<u);
    cout<<"PASS F9(U,R33[1]) is not eliminated by the last linear solve"<<endl;
}
