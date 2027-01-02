// Requires sigma_common.hpp. Use the same signed diagram for every test.
void lowcs(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto A=[](int s,Id b){return cell(194,s,b);};
    auto B=[](int s,Id b){return cell(193,s,b);};
    auto C=[](int s,Id b){return cell(192,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto project=[](const List& I,const List& T){
        direct(I,T);
        for(int x:I) for(int y:T) if(h(x,y)){
            for(int p:I) assert(!h(p,x) && !h(y,p));
        }
    };
    List I{A(17,2),A(19,1),A(19,4),A(23,1),A(24,4)},T;
    append(T,193,18,26);
    ac(I);
    project(I,T);
    for(int x:I) assert(!h(x,B(27,8)));
    for(int y:T){
        Row q;
        for(int j=0;j<3;++j) plus_in(q,m.entry(I[j],y));
        if(y!=B(25,8) && y!=B(26,2) && y!=B(26,8)) assert(q.empty());
        assert(m.entry(I[3],y)==((y==B(25,8) || y==B(26,2)) ? one : zero));
        assert(m.entry(I[4],y)==(y==B(26,8) ? one : zero));
    }
    m.column(A(17,2),201,18,12);

    // Bottom of the cone. All inputs above 26 except B27[8].
    I={B(26,2)};
    append(I,193,27,29);
    I.erase(find(I.begin(),I.end(),B(27,8)));
    T={C(30,2),C(30,16),C(30,4)};
    project(I,T);
    for(int x:I){
        assert(m.entry(x,T[0])==(x==B(27,1) ? one : zero));
        assert(m.entry(x,T[1])==(x==B(27,16) ? one : zero));
        assert(m.entry(x,T[2])==(x==B(28,1) ? one : zero));
    }
    // Early direct top rows. The other top tests use the pair calculation.
    append(I,201,26,29);
    List early;
    append(early,200,27,29);
    T={X(30,1)};
    for(int y:early){
        assert(!h(y,X(30,1)));
        if(y!=X(28,2) && y!=X(29,2) && y!=X(29,8) && y!=X(29,16))
            T.push_back(y);
    }
    project(I,T);
    for(int x:I) for(int y:T) assert(m.entry(x,y).empty());

    // The product is a class on the full tail even after a specified null.
    I.clear();append(I,200,29,31);
    T={Y(32,1)};
    project(I,T);
    for(int x:I) assert(m.entry(x,T[0])==(x==X(29,2) ? one : zero));
    I.clear();append(I,200,30,32);
    T={Y(32,4),Y(33,2)};
    project(I,T);
    for(int x:I){
        assert(m.entry(x,T[0])==(x==X(30,8) ? one : zero));
        assert(m.entry(x,T[1])==((x==X(30,1) || x==X(30,2)) ? one : zero));
    }
    I.clear();append(I,200,31,33);
    T={Y(33,8),Y(34,32)};
    project(I,T);
    for(int x:I){
        assert(m.entry(x,T[0])==(P.cells[x].s==31 ? one : zero));
        assert(m.entry(x,T[1])==(x==X(31,1) ? one : zero));
    }
    assert(P.group[200][31].size()==3);
    auto supply=[&](int x,int t,Id mask){
        List J;
        append(J,200,P.cells[x].s+1,t);
        project(List{x},J);
        for(int j=P.cells[x].s+1;j<t;++j) m.column(x,200,j,0);
        m.column(x,200,t,mask);
    };
    supply(Z(26,2),29,16);
    supply(Z(27,4),30,32);
    supply(Z(27,8),30,16);
    supply(Z(28,8),30,64);
    supply(Z(29,1),31,6);
    cout<<"PASS degree-194 lift, restricted connecting class and corrections through 31"<<endl;
}
