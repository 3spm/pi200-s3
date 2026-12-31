void check(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto A=[](int s,Id b){return cell(177,s,b);};
    auto B=[](int s,Id b){return cell(178,s,b);};
    auto C=[](int s,Id b){return cell(179,s,b);};
    auto direct_lift=[](const List& I,const List& O) {
        ac(I);direct(I,O);
        for(int i:I)for(int j:O)if(h(i,j))for(int k:I)assert(!h(j,k));
    };
    auto pair_entry=[&](int i,int j,int y){
        Row p=m.entry(i,y);plus_in(p,m.entry(j,y));return p;
    };
    List I{C(24,2),C(24,4),C(25,1)},O;
    append(O,178,25,28);
    direct_lift(I,O);
    Row z=pair_entry(I[0],I[1],B(28,1));
    for(int j:O){
        if(P.cells[j].s<28)for(int i:I)assert(m.entry(i,j).empty());
        bool hit=(j==B(28,1)||j==B(28,2));
        assert(pair_entry(I[0],I[1],j)==(hit?z:zero));
        assert(m.entry(I[2],j)==(hit?one:zero));
    }
    cout<<"PASS C24[6] through 28 via C25[1] and each summand through 27"<<endl;

    // The B29 test is independent of the choice of lift of C24[6].
    I={C(24,2),C(24,4)};append(I,179,25,28);
    O={B(28,1),B(29,1)};
    direct(I,O);
    for(int i:I)for(int j:O)if(h(i,j)){
        for(int k:I)assert(!h(k,i));
        for(int k:O)assert(!h(k,i));
        assert(i==I[0]||i==I[1]||i==C(25,1));
    }
    cout<<"PASS B29[1] after the common B28[1] correction"<<endl;

    // Single projection for the ordinary lift through 28.
    I={B(24,1),B(24,2),B(24,4),B(24,8),B(25,1),B(25,2),B(26,1)};
    O.clear();append(O,177,25,28);
    direct_lift(I,O);
    for(int j:O) {
        assert(m.entry(B(25,1),j)==(j==A(27,8)?one:zero));
        assert(m.entry(B(25,2),j)==(j==A(28,8)?one:zero));
        assert(m.entry(B(26,1),j)==(j==A(28,4)?one:zero));
        for(int k=0;k<4;k++){
            if(j!=A(27,8)&&j!=A(28,8)&&j!=A(28,4)&&j!=A(28,2))
                assert(m.entry(I[k],j).empty());
            if(k>=2&&j==A(28,2))assert(!h(I[k],j));
        }
    }
    I.clear();append(I,178,24,28);
    O={A(28,2),A(29,1)};
    direct(I,O);
    for(int i:I)for(int j:O)if(h(i,j))assert(i==B(24,1)||i==B(24,2));
    cout<<"PASS all B24 lifts modulo A28[2] and unchanged A29[1] test"<<endl;

    // Explicit Moore lift, conditional only on the A28[2] test vanishing.
    I={B(24,1),B(24,2),B(24,4),B(24,8),B(25,1),C(25,1)};
    O.clear();append(O,177,25,28);append(O,178,25,28);
    direct_lift(I,O);
    auto M=[&](int y){return pair_entry(I[0],I[1],y);};
    Row u=M(A(27,8)),v=M(B(26,4)),r=M(A(28,2)),f=M(B(28,1));
    for(int j:O){
        Row a=M(j),b=pair_entry(I[2],I[3],j);
        auto q=m.entry(I[4],j),w=m.entry(I[5],j);
        assert(b==((j==B(26,4)||j==A(28,4)||j==B(28,4))?one:zero));
        assert(q==((j==A(27,8)||j==B(27,4)||j==B(28,1)||j==B(28,2))?one:zero));
        assert(w==((j==B(28,1)||j==B(28,2))?one:zero));
        if(b==one)plus_in(a,v);
        if(q==one)plus_in(a,u);
        if(w==one){plus_in(a,u);plus_in(a,f);}
        assert(a==((j==A(28,2)||j==B(28,4))?r:zero));
    }
    cout<<"PASS Moore lift through 28 modulo the single ordinary test"<<endl;
}
