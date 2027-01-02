// Include after sigma_common.hpp. Use the same signed diagram as sigcross.
void n21_in(const Computation& c){
    using namespace sigma;
    assert(max_gap>=9);
    MatrixTest m{c};
    auto A=[](int s,Id b){return cell(194,s,b);};
    auto B=[](int s,Id b){return cell(193,s,b);};
    auto C=[](int s,Id b){return cell(192,s,b);};
    auto N=[](int s,Id b){return cell(190,s,b);};
    auto M=[](int s,Id b){return cell(189,s,b);};
    auto L=[](int s,Id b){return cell(188,s,b);};
    auto project=[](const List& I,const List& T){
        direct(I,T);
        for(int x:I)for(int y:T)if(h(x,y))
            for(int z:I)assert(!h(z,x) && !h(y,z));
    };
    auto supply=[&](int x,int n,int t,Id mask){
        List T;append(T,n,P.cells[x].s+1,t);
        project(List{x},T);
        for(int s=P.cells[x].s+1;s<t;++s)m.column(x,n,s,0);
        m.column(x,n,t,mask);
    };
    // Lift A18[5] through 23. The only three omitted outputs are handled separately.
    List I{A(18,1),A(18,4),A(19,1),A(19,4)},T;
    List skip{B(23,1),B(24,4),B(25,8)},all;
    append(all,193,19,25);
    for(int y:all)if(find(skip.begin(),skip.end(),y)==skip.end()){
        T.push_back(y);
        for(int z:skip)assert(!h(z,y));
    }
    ac(I);project(I,T);
    auto pairrow=[&](int y){
        Row r=m.entry(I[0],y);plus_in(r,m.entry(I[1],y));return r;
    };
    Row j=pairrow(B(23,2)),d=pairrow(B(25,1)),jd=j;
    plus_in(jd,d);
    for(int y:T){
        if(y!=B(22,1)){
            Row v=(y==B(23,2)||y==B(25,4)) ? j :
                  y==B(24,1) ? jd : (y==B(25,1)||y==B(25,2)) ? d : zero;
            assert(pairrow(y)==v);
        }
        bool b=y==B(23,2)||y==B(24,1)||y==B(25,4);
        assert(m.entry(I[2],y)==(b||y==B(22,1)?one:zero));
        assert(m.entry(I[3],y)==(b?one:zero));
    }
    m.column(I[0],201,19,30);m.column(I[1],201,19,0);
    supply(A(20,1),193,23,1);
    for(int y:T)assert(!h(A(20,1),y));
    supply(A(23,1),193,25,8);
    supply(A(24,4),193,26,8);
    assert(h(A(18,1),B(27,8))==1);
    (void)m.entry(A(18,1),B(27,8));
    assert(!h(A(18,4),B(27,8)));
    for(int s=19;s<=26;++s)for(int x:P.group[194][s])assert(!h(x,B(27,8)));
    for(int s=21;s<=26;++s)for(int x:P.group[193][s])assert(!h(x,B(27,8)));
    for(int x:{B(24,1),B(24,4)})for(int y:P.group[193][25])assert(!h(x,y));
    I={B(24,1),B(24,4)};append(I,193,25,26);
    int y0=C(27,2);
    project(I,List{y0});
    Row k=m.entry(B(25,1),y0);
    for(int x:I){
        Row v=(x==B(24,1)||x==B(24,4)||x==B(25,4)) ? one :
              (x==B(25,1)||x==B(25,2)) ? k : zero;
        assert(m.entry(x,y0)==v);
    }

    // N21[4] through 29. The bit at M29[8] is forced by the tail.
    int n=N(21,4),u=N(26,4),v=N(27,1);
    I={n,u,v}; T.clear(); append(T,189,22,29);
    ac(I);project(I,T);
    Row eq;
    for(int y:T){
        if(y!=M(29,8)){
            bool a=y==M(28,16)||y==M(29,16);
            bool b=y==M(29,4)||y==M(29,16);
            assert(m.entry(u,y)==(a?one:zero));
            assert(m.entry(v,y)==(b?one:zero));
            if(a||b)plus_in(eq,m.entry(n,y));
            else assert(m.entry(n,y).empty());
        }
    }
    assert(eq.empty());
    // Tail projections through 34, before imposing a null at the next symbol.
    auto tail=[&](int s,int t,initializer_list<pair<int,Id>> rows){
        List J,O; append(J,189,s,t-1);
        for(auto [y,mask]:rows)O.push_back(y);
        project(J,O);
        for(auto [y,mask]:rows)for(int x:J){
            bool hit=P.cells[x].s==s && ((mask>>P.cells[x].i)&1);
            assert(m.entry(x,y)==(hit?one:zero));
        }
    };
    tail(29,32,{{L(32,16),8}});
    I.clear();append(I,189,30,32);
    T={L(32,8),L(33,4),L(33,32)};
    project(I,T);
    Row t=m.entry(M(30,4),T[1]);
    for(int x:I){
        bool a=x==M(30,4)||x==M(30,8);
        assert(m.entry(x,T[0])==(a?one:zero));
        assert(m.entry(x,T[1])==(a?t:(x==M(31,4)?one:zero)));
        assert(m.entry(x,T[2])==(x==M(30,8)||x==M(31,4)?one:zero));
    }
    tail(31,34,{{L(33,2),9},{L(33,4),4},{L(34,1),1}});
    tail(32,34,{{L(34,16),2}});
    assert(P.group[189][30].size()==4 && P.group[189][31].size()==6);
    assert(P.group[189][32].size()==5);
    supply(N(26,1),189,30,1); supply(N(28,1),189,30,2);
    supply(N(28,2),189,31,2); supply(N(29,1),189,31,16);
    supply(N(27,32),189,31,48);
    supply(N(30,1),189,32,1); supply(N(30,16),189,32,4);
    supply(N(28,8),189,32,24); supply(N(29,8),189,32,8);

    // Through 33 the only extra mask needed is 3 modulo 4,8.
    I.clear();append(I,189,33,35);
    T={L(35,8),L(36,8)};
    project(I,T);
    Row r=m.entry(M(33,1),T[1]),rp=r;plus_in(rp,one);
    for(int x:I){
        bool b=x==M(33,1)||x==M(33,2);
        assert(m.entry(x,T[0])==(b||x==M(33,16)?one:zero));
        assert(m.entry(x,T[1])==(b?r:(x==M(33,16)?rp:zero)));
    }
    assert(P.group[189][33].size()==5);
    supply(N(31,2),189,33,4);supply(N(31,4),189,33,8);
    // A separate lift from 25 supplies that mask. First lift through 30.
    I={N(25,4),N(26,1),N(27,1)};
    T.clear();append(T,189,26,30);T.push_back(M(33,1));
    ac(I);project(I,T);
    for(int y:T){
        Row q;
        for(int x:I)plus_in(q,m.entry(x,y));
        assert(q==(y==M(33,1)?one:zero));
    }
    // None of the above changes clearing 31 or 32 can reach this test.
    for(int x:{N(28,2),N(29,1),N(27,32),N(30,1),N(30,16),N(28,8),N(29,8)})
        assert(!h(x,M(33,1)));

    // nu on the degree-190 lift. Every change starts at or after 25.
    T.clear();append(T,193,22,25);
    project(List{n},T);
    for(int s=22;s<=25;++s)m.column(n,193,s,s==24?5:s==25?3:0);
    assert(!h(n,B(27,8)) && !h(N(25,4),B(27,8)));
    for(int x:P.group[190][26])assert(!h(x,B(27,8)));

    // The residual class from 26, after removing the two earlier symbols.
    I.clear();append(I,193,26,28);
    T={C(28,64),C(28,32),C(29,2)};
    project(I,T);
    for(int x:I){
        assert(m.entry(x,T[0])==(x==B(26,4)?one:zero));
        assert(m.entry(x,T[1])==(x==B(26,16)?one:zero));
        assert(m.entry(x,T[2])==(x==B(26,1)?one:zero));
    }
    I={B(26,2)};append(I,193,27,29);
    T={C(30,2),C(30,16),C(30,4)};
    project(I,T);
    for(int x:I){
        assert(m.entry(x,T[0])==(x==B(27,1)?one:zero));
        assert(m.entry(x,T[1])==(x==B(27,16)?one:zero));
        assert(m.entry(x,T[2])==(x==B(27,8)||x==B(28,1)?one:zero));
    }
    cout<<"PASS A18[5], N21[4] through 33 and residual bottom from 26"<<endl;
}
