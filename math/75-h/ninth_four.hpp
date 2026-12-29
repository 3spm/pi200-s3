// Stable Moore cone on degrees 194,195 and the cell in degree 197.
// Signed calculation of estables.py.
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
    auto S=[&](int t,Id b){return cell(192,t,b);};
    int U=B(24,1), V=B(26,2), W=B(27,1), C=T(25,2), L=B(30,4);
    auto joint=[&](const List& inputs, const List& outputs){
        for(int x:inputs)for(int y:inputs)assert(!h(x,y));
        for(int y:outputs){
            for(int z:outputs)assert(!h(y,z));
            for(int x:inputs)assert(!h(y,x) && h(x,y)<=1);
        }
    };
    List inputs{U,V,W,C},outputs{L};
    for(int n:{193,194,196}){
        int last=n==193?29:n==194?28:25;
        for(int s=24;s<=last;++s)for(int y:P.group[n][s])
            if(any_of(inputs.begin(),inputs.end(),[&](int x){return h(x,y);}))
                outputs.push_back(y);
    }
    joint(inputs,outputs);
    Row a=direct(U,R(29,32));
    for(int x:inputs)for(int y:outputs){
        if(y==L && x!=V)continue;
        Row expected;
        if(x==U){
            if(y==R(29,1)||y==B(27,4)||y==X(25,2))expected=one;
            if(y==R(29,32)||y==B(28,2)||y==B(28,8))expected=a;
        }
        if(x==V && (y==R(29,32)||y==B(28,2)||y==B(28,8)))expected=one;
        if(x==W && y==R(29,1))expected=one;
        if(x==C && y==B(27,4))expected=one;
        assert(direct(x,y,P.degree(x,y)==3)==expected);
    }
    for(int y:{R(29,1),R(29,32),B(27,4),B(28,2),B(28,8),X(25,2)})
        assert(find(outputs.begin(),outputs.end(),y)!=outputs.end());
    for(int s=28;s<=29;++s)for(int x:P.group[194][s])assert(!h(x,L));
    for(int s=26;s<=29;++s)for(int x:P.group[195][s])assert(!h(x,L));
    cout<<"PASS Moore input through 28 and null on 24, product mask 2 at 25"<<endl;

    // Raw obstruction kernels and changes to the lift.
    d2(193,30,{2,48,0,0});
    d2(193,31,{0,1,0,0,48,0});
    d2(193,32,{0,0,0,48,0});
    d2(193,33,{4,0,4,48});
    auto test=[&](int s,int y,Id mask,int u=0,Id bits=0,Row value={}){
        for(int t=s;t<P.cells[y].s;++t)for(int x:P.group[193][t]){
            Row expected;
            if(t==s && (bit(x)&mask))expected=one;
            if(t==u && (bit(x)&bits))expected=value;
            assert(direct(x,y)==expected);
        }
    };
    test(30,S(33,8),4);
    test(31,S(34,2),1);
    test(31,S(35,8),9,31,2,direct(R(31,2),S(35,8)));
    test(32,S(35,4),0,33,5,one);
    test(32,S(36,8),6,33,5,direct(R(33,1),S(36,8)));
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

    // Moore product of the connecting class starting at R33.
    for(int x:{R(33,1),R(33,4)}){
        col(x,193,34,0);
        col(x,195,34,x==R(33,1)?1:2,1);
    }
    for(int x:P.group[194][33])col(x,195,34,0);

    // Read r from eta F and the known d7 on T28[4].
    int D=X(23,1),H=X(24,8);
    List early{U,V,W,D,H},tests;
    for(int s=23;s<=28;++s)for(int y:P.group[195][s]){
        if(y==T(28,2))continue;
        if(any_of(early.begin(),early.end(),[&](int x){return h(x,y);}))
            tests.push_back(y);
        for(int x:early){
            if(x==D && (y==T(26,4)||y==T(28,4))){
                assert(h(x,y)<=1);
                continue;
            }
            bool e=(x==U && (y==T(26,4)||y==T(27,1)))||
                   (x==D && y==T(27,1))||(x==H && y==T(26,4));
            assert(direct(x,y)==(e?one:zero));
        }
    }
    joint(early,tests);
    // Only B27[4] is allowed as an extra bottom cell. It does
    // not reach any test output on T through 28.
    for(int s=24;s<=27;++s)for(int y:P.group[194][s])
        for(int x:inputs)if(h(x,y)){
            assert(y==B(27,4));
            for(int t=s+1;t<=28;++t)
                for(int z:P.group[195][t])assert(!h(y,z));
        }
    col(X(26,8),195,28,2);
    col(R(33,1),194,34,0); col(R(33,4),194,34,0);
    col(R(33,1),194,35,2); col(R(33,4),194,35,1);
    for(int x:P.group[193][34])col(x,194,35,0);
    cout<<"PASS eta F and hidden eta on R33[5], so r equals X23[1] to T28[4]"<<endl;

    // Two external third differentials whose only possible raw output
    // is the indicated bit. The chart identifications use sigma3, period.
    auto third=[&](int x, int y){
        int n=P.cells[x].n-1,s=P.cells[x].s;
        col(x,n,s+2,0);
        for(int z:P.group[n][s+3])if(z!=y)assert(direct(x,z).empty());
        return direct(x,y);
    };
    Row qW=third(cell(188,27,4),cell(187,30,1));
    Row alpha=third(T(33,2),B(36,1));
    assert(qW==direct(W,L));
    Row qU=direct(U,L),qC=direct(C,L),rho=direct(D,T(28,4));
    Row complement=rho; plus_in(complement,one);
    assert(c.equations.reduce(ring.product(qW,complement)).empty());
    cout<<"PASS two third entries and rho fixed at one, d9 coefficient qU + qC"<<endl;

    // The unique primary sigma product in S(202,26).
    auto P2=[&](int t,Id b){return cell(202,t,b);};
    auto Q=[&](int t,Id b){return cell(201,t,b);};
    int Z=P2(26,4);
    for(int x:P.group[195][25])col(x,202,26,bit(x)==1?4:0);
    assert(find(P.group[202][26].begin(),P.group[202][26].end(),Z)!=P.group[202][26].end());

    // Multiply by alpha and reduce. Then distribute the individual
    // monomial factors with their signed relations, setting the two
    // known third bits to 1 and 1+rho to 0.
    assert(qW.size()==1 && alpha.size()==1 && complement.size()==1);
    auto expand=[&](auto& self,Id k)->Row{
        if(k==0 || k==qW[0] || k==alpha[0])return one;
        if(k==complement[0])return zero;
        Row r=c.equations.reduce({k});
        if(r!=Row{k}){
            Row s;
            for(Id i:r){assert(i<k);plus_in(s,self(self,i));}
            return s;
        }
        Row factors=ring.monomials().at(k);
        if(factors.size()==1)return r;
        Row s=one;
        for(Id i:factors){assert(i<k);s=ring.product(s,self(self,i));}
        return s;
    };
    auto vanish=[&](const Row& r){
        Row total;
        Row reduced=c.equations.reduce(ring.product(alpha,r));
        for(Id k:reduced)plus_in(total,expand(expand,k));
        assert(total.empty());
    };

    // Lift Z through 33. At each stage discard inputs previously
    // forced zero, checking they have no remaining input predecessors.
    List candidates{Z},discarded;
    for(int s=27;s<33;++s)for(int x:P.group[202][s])candidates.push_back(x);
    auto contains=[](const List& l,int x){return find(l.begin(),l.end(),x)!=l.end();};
    auto sources=[&](const List& targets){
        List active;
        for(int x:candidates)if(!contains(discarded,x)){
            for(int y:discarded)assert(!h(x,y));
            for(int y:targets)if(h(x,y)){active.push_back(x);break;}
        }
        joint(active,targets);
        return active;
    };
    List first{Q(29,4),Q(29,16)};
    auto first_inputs=sources(first);
    for(int x:first_inputs)for(int y:first)
        assert(direct(x,y)==((x==P2(27,2)&&y==Q(29,4))||
                              (x==P2(27,4)&&y==Q(29,16))?one:zero));
    for(int x:{P2(27,2),P2(27,4)}){
        assert(contains(first_inputs,x));
        discarded.push_back(x);
    }
    List second{Q(30,4),Q(30,8)};
    auto second_inputs=sources(second);
    for(int x:second_inputs)for(int y:second)
        assert(direct(x,y)==(x==P2(28,8)||(x==P2(28,32)&&y==Q(30,8))?one:zero));
    for(int x:{P2(28,8),P2(28,32)}){
        assert(contains(second_inputs,x));
        discarded.push_back(x);
    }
    List last{Q(31,8),Q(32,1),Q(32,4),Q(33,2)};
    auto last_inputs=sources(last);
    assert(contains(last_inputs,Z));
    auto total=[&](int x){
        Row sum;
        for(int y:last)plus_in(sum,direct(x,y));
        return sum;
    };
    for(int x:last_inputs)if(x!=Z)vanish(total(x));
    cout<<"PASS four projections on actual lift of the sigma product at (202,26)"<<endl;

    // The final two signed entries have span four. The second has
    // height two and uses the unshifted coefficient of Milnor index 0.
    Row dbl=direct(cell(200,25,4),cell(200,29,2));
    int A28=cell(200,28,1);
    assert(h(U,A28)==2 && P.degree(U,A28)==7);
    Row mixed;
    for(auto& [k,v]:c.operation(U,A28))
        if(k==alg.base[7])plus_in(mixed,c.equations.reduce(v));
    Row residue=total(Z);
    for(const Row& r:{qU,qC,one,dbl,mixed})plus_in(residue,r);
    // Subtract the already zero test on 28[2] before distributing.
    assert(contains(last_inputs,P2(28,2)));
    plus_in(residue,total(P2(28,2)));
    Row final;
    for(Id k:residue) plus_in(final,expand(expand,k));
    assert(final.empty());
    cout<<"PASS d9 coefficient = 1 + double coefficient + mixed coefficient"<<endl;
}
