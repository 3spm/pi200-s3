// Include after sigma_common.hpp. This uses the same placement as lowcs.
void eta_in(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto B=[](int s,Id b){return cell(193,s,b);};
    auto A=[](int s,Id b){return cell(194,s,b);};
    auto V=[](int s,Id b){return cell(195,s,b);};
    auto project=[](const List& I,const List& T){
        direct(I,T);
        for(int x:I)for(int y:T)if(h(x,y))
            for(int p:I)assert(!h(p,x) && !h(y,p));
    };
    // These are separate lift changes, added after the initial construction.
    List R{A(22,1),A(25,1),A(25,2)}, J;
    append(J,193,23,28);
    ac(R);project(R,J);
    for(int x:R)for(int y:J){
        bool hit=(x==R[0] && y==B(28,4)) ||
                 (x==R[1] && y==B(28,8)) ||
                 (x==R[2] && (y==B(28,2) || y==B(28,8)));
        assert(m.entry(x,y)==(hit ? one : zero));
    }
    List I{B(26,2),B(27,2),B(27,4)};
    for(int x:I)for(int y:P.group[193][28])assert(!h(x,y));
    // eta cone, relative to a specified bottom. V26 is zero.
    I.push_back(B(28,4)); I.push_back(B(28,8));
    append(I,193,29,29);
    I.push_back(V(27,4)); I.push_back(V(28,1));
    List T;
    append(T,194,27,30);
    ac(I);project(I,T);
    for(int x:I)for(int y:T){
        if(x==V(27,4) && y==A(30,16)){
            // This coefficient is absorbed into B28[4], whatever its value.
            assert(h(x,y)==1); (void)m.entry(x,y); continue;
        }
        bool hit=(y==A(29,8) && (x==B(27,2)||x==B(27,4)||x==V(27,4))) ||
                 (y==A(30,4) && (x==B(26,2)||x==V(28,1))) ||
                 (y==A(30,8) && (x==B(28,8)||x==V(27,4))) ||
                 (y==A(30,16) && x==B(28,4));
        assert(m.entry(x,y)==(hit ? one : zero));
    }
    // The next symbol extends over the whole remaining tail.
    auto tail=[&](int s,int t,initializer_list<pair<int,Id>> rows){
        List L,O;
        append(L,194,s,t-1);
        for(auto [y,mask]:rows)O.push_back(y);
        project(L,O);
        for(auto [y,mask]:rows)for(int x:L){
            bool hit=P.cells[x].s==s && ((mask>>P.cells[x].i)&1);
            assert(m.entry(x,y)==(hit ? one : zero));
        }
    };
    assert(P.group[194][31].size()==4);
    assert(P.group[194][32].size()==7);
    assert(P.group[194][33].size()==5);
    tail(31,35,{{B(33,8),6},{B(35,4),4}});
    tail(32,35,{{B(34,1),5},{B(34,64),16},{B(35,1),1}});
    tail(33,36,{{B(35,32),2},{B(36,32),18}});
    auto supply=[&](int x,int t,Id mask){
        assert(P.cells[x].s>=27);
        List O; append(O,194,P.cells[x].s+1,t);
        project(List{x},O);
        for(int j=P.cells[x].s+1;j<t;++j)m.column(x,194,j,0);
        m.column(x,194,t,mask);
    };
    supply(V(27,1),31,1); supply(V(29,8),31,8);
    supply(V(29,1),32,2); supply(V(30,1),32,8);
    supply(V(29,4),32,32); supply(V(28,8),32,72);
    supply(V(31,1),33,1); supply(V(31,16),33,4); supply(V(31,2),33,8);
    cout<<"PASS normalized B28 and eta null through 33 with V26 zero"<<endl;
}
