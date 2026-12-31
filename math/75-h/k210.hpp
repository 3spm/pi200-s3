#include "../66-hidden19/sigma_common.hpp"

namespace k210 {
using namespace sigma;
using Mat=map<int,Row>;

List layer(int n,int s,Id mask=~Id(0)){
    List r;
    Id bits=0;
    for(int x:P.group[n][s]){
        Id b=Id(1)<<P.cells[x].i;
        if(mask&b){bits|=b;r.push_back(x);}
    }
    if(mask!=~Id(0))assert(bits==mask);
    return r;
}
List span(int n,int s,int u){
    List r;append(r,n,s,u);return r;
}
List join(initializer_list<List> x){
    List a;
    for(auto& v:x)a.insert(a.end(),v.begin(),v.end());
    return a;
}

// Zero outside the explicit support, including all allowed nulls.
struct Test:MatrixTest{
    void rows(const List& src,const map<int,Mat>& lines){
        List out;
        for(auto& [y,row]:lines)out.push_back(y);
        direct(src,out);ac(out);
        for(auto& [y,row]:lines){
            for(auto& [x,u]:row)assert(find(src.begin(),src.end(),x)!=src.end());
            for(int x:src){
                if(h(x,y)){
                    for(int z:src)assert(!h(z,x));
                    for(int z:out)assert(!h(z,x));
                }
                assert(entry(x,y)==(row.contains(x)?row.at(x):zero));
            }
        }
    }
    void cols(int n,int s,int m,int t,List masks){
        assert(masks.size()==P.group[n][s].size());
        for(int x:P.group[n][s])column(x,m,t,masks.at(P.cells[x].i));
    }
    void first(int x,int n,int t,Id bits){
        for(int s=P.cells[x].s+1;s<t;s++)column(x,n,s,0);
        column(x,n,t,bits);
    }
};
}

void check(const Computation& c){
    using namespace k210;
    Test t{{c}};
    auto stem=[](int n){return [=](int s,Id i){return cell(n,s,i);};};
    auto U=stem(196),T=stem(195),Q=stem(198),Y=stem(199),X=stem(200),Z=stem(201);
    auto A=stem(209),B=stem(210),C=stem(211),D=stem(212),E=stem(213),F=stem(214);

    // Identify the scalar by the nonzero rank of d3 from (211,30).
    t.cols(211,30,210,32,{0,64,8,0,64});
    t.cols(211,31,210,33,{2,0,8,0,32,32});
    auto l=t.entry(C(30,1),B(33,1));
    t.rows(span(211,30,31),{
        {B(32,64),{{C(30,2),one},{C(30,16),one}}},
        {B(32,8),{{C(30,4),one}}},
        {B(33,1),{{C(30,1),l}}},
        {B(33,4),{}},
        {B(33,16),{{C(30,2),one},{C(30,16),one}}}
    });
    // The first two terms of x and the lift used for sigma.
    for(int x:layer(189,24,13))t.column(x,188,26,0);
    t.rows(join({{U(25,2)},span(196,26,29)}),{{T(30,4),{{U(26,16),one}}}});
    // Move nu x to 29. X and Z include every possible cone correction.
    List nsrc=join({{U(25,2)},layer(196,26,47),span(196,27,28),span(200,25,28)});
    for(int x:join({{U(25,2)},layer(196,26)})){
        t.column(x,199,27,0);
        if(P.cells[x].s==25)t.column(x,199,26,0);
    }
    t.cols(199,28,198,30,{1,0,0,8,16});
    t.column(X(26,1),199,28,2);
    t.rows(join({{Y(28,4)},span(201,25,28)}),{
        {X(27,4),{{Z(25,1),one}}},
        {X(29,2),{{Y(28,4),one},{Z(25,1),t.entry(Z(25,1),X(29,2))}}}
    });
    t.rows(nsrc,{{Y(29,4),{}}});
    t.cols(199,29,198,31,{0,0,0,4,0,4});
    t.first(X(25,4),199,29,1);
    t.first(X(27,1),199,29,40);
    t.rows(join({layer(199,29,18),span(199,30,31)}),{
        {Q(32,32),{{Y(29,2),one}}},
        {Q(32,8),{{Y(30,1),one}}},
        {Q(32,128),{{Y(30,2),one},{Y(30,8),one}}}
    });
    t.column(X(28,1),199,30,4);
    t.column(X(28,16),199,30,10);

    // Move kappa x to 32.
    t.cols(211,28,210,30,{4,0,0,32});
    t.rows(join({{B(30,16)},span(210,31,33)}),{
        {A(34,16),{{B(30,16),one}}}
    });
    t.cols(210,31,209,33,{174,8,0,32,0});
    t.cols(211,29,210,31,{4,0,20,0,0,16});
    t.first(C(29,2),210,32,1);
    t.first(C(28,2),210,32,32);
    t.rows(join({layer(210,32,22),span(210,33,34)}),{
        {A(34,8),{{B(32,4),one}}},
        {A(35,8),{{B(32,16),one}}}
    });

    // Compare nu(kappa x) with kappa(nu x) twice.
    t.column(B(32,2),213,33,16);
    Row s=t.entry(F(29,1),E(33,32));
    t.rows(span(214,29,32),{
        {E(31,8),{{F(29,1),one},{F(29,32),one}}},
        {E(32,1),{{F(29,2),l}}},
        {E(32,128),{{F(30,2),one}}},
        {E(33,16),{{F(29,2),l}}},
        {E(33,32),{{F(29,1),s},{F(29,32),s},{F(30,2),one},
                   {F(29,2),t.entry(F(29,2),E(33,32))}}}
    });
    t.rows(join({layer(210,33,20),span(210,34,36)}),{
        {A(36,2),{{B(34,8),one}}},
        {A(36,8),{{B(33,4),one}}},
        {A(36,64),{{B(34,2),one}}},
        {A(36,128),{{B(33,16),one},{B(34,1),one},{B(34,2),one},{B(34,4),one}}},
        {A(37,32),{{B(34,2),one},{B(34,4),one}}}
    });
    t.rows(join({{B(33,16),B(34,1)},span(214,29,34)}),{
        {E(32,1),{{F(29,2),l}}},
        {E(35,2),{{B(34,1),one},{F(29,2),t.entry(F(29,2),E(35,2))}}}
    });
    t.rows(span(210,35,37),{
        {A(37,8),{{B(35,2),one}}},
        {A(37,16),{{B(35,8),one}}},
        {A(37,64),{{B(35,32),one},{B(35,128),one},{B(35,256),one}}},
        {A(38,2),{{B(35,256),one}}},
        {A(38,4),{{B(35,256),one},{B(35,8),one}}}
    });
    cout<<"PASS kappa x through 35, two nu tests and ninth coefficient"<<endl;
    // The two restrictions of the double Moore pairing.
    t.cols(189,24,189,25,{2,0,0,2,0,0});
    t.cols(212,26,211,28,{0,0,0});
    t.cols(211,27,211,28,{0,0,8});
    t.cols(211,28,210,30,{4,0,0,32});
    t.rows(join({span(211,27,28),span(212,27,28)}),{{C(29,1),{}}});
    t.rows(join({layer(211,29),span(212,27,29)}),{
        {C(30,2),{{C(29,1),one}}}
    });
    t.first(D(25,4),211,29,24);
    t.first(D(26,1),211,29,8);
    t.first(D(28,16),211,31,48);
    // C29[39] has an extension to 32 by the 30 corrections 4 and (possibly) 2.
    // The 64 coordinate has its own independent second entry.
    t.rows(join({layer(211,29,39),span(211,30,31)}),{
        {B(32,1),{{C(29,1),one},{C(29,2),one}}},
        {B(32,2),{}},{B(32,4),{}},
        {B(32,8),{{C(29,1),one},{C(30,4),one}}},
        {B(32,16),{{C(29,1),one},{C(29,4),one}}},
        {B(32,32),{}}
    });
    t.cols(211,29,211,30,{2,0,8,0,0,16});
    t.rows(join({{C(30,8)},span(211,31,32)}),{
        {B(33,2),{{C(31,1),one}}},
        {B(33,8),{{C(31,4),one}}},
        {B(33,32),{{C(31,16),one},{C(31,32),one}}}
    });
    // Last two tests on the cone. Coordinates of the bottom at 35
    // which were excluded by the second differential are omitted.
    List all=join({{C(30,8)},layer(211,31,10),span(211,32,36),
                   layer(210,35,501),layer(210,36)});
    Row p=t.entry(C(30,8),B(37,1)),q=t.entry(C(31,8),B(37,1));
    t.rows(all,{
        {B(35,1),{{C(30,8),one},{C(31,8),one},{C(32,4),one}}},
        {B(37,1),{{C(30,8),p},{C(31,8),q},{C(32,4),q},{B(35,256),one}}}
    });
    cout<<"PASS double Moore and residual scalar at 37"<<endl;
}
