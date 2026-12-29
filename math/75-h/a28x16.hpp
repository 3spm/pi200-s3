#include "../66-hidden19/sigma_common.hpp"
#include "nu_support.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto Y=[](int s,Id m){return cell(199,s,m);};
    auto X=[](int s,Id m){return cell(200,s,m);};
    auto sum=[&](const List& S,int y){
        Row r;
        for(int x:S)plus_in(r,t.entry(x,y));
        return r;
    };
    auto compare=[&](const List& S,const List& D,const List& units){
        for(int y:D)
            assert(sum(S,y)==(find(units.begin(),units.end(),y)!=units.end()?one:zero));
    };
    List A{Y(15,64),Y(15,128)};
    List B{Y(15,64),Y(15,128),Y(15,1),Y(16,32),Y(16,64)};
    ac(B);
    List t20;
    append(t20,198,15,20);
    direct(B,t20);
    compare(A,t20,{});
    compare(B,t20,{});
    cout<<"PASS two lifts through T20"<<endl;

    // Read the eta products and the ordinary correction simultaneously.
    int z=cell(201,14,16);
    List I=B;
    I.push_back(z); ac(I);
    List x17;
    append(x17,200,14,17);
    direct(I,x17);
    compare(A,x17,{X(16,8)});
    compare(B,x17,{X(16,4),X(17,2),X(17,8),X(17,32)});
    compare({z},x17,{X(16,4),X(17,2),X(17,4),X(17,32),X(17,64)});
    cout<<"PASS eta products and connecting image through X17"<<endl;

    // Verify the complete incoming corrections for Y16 and Y17 in
    // the same splitting used to read the doubles through Y18.
    int u=X(12,2),a=X(14,2),b=X(14,64),d=X(15,64);
    List J=B;
    for(int x:{u,a,b,d})J.push_back(x);
    ac(J);
    List y18;
    append(y18,199,12,18);
    direct(J,y18);
    compare(A,y18,{Y(16,256)});
    compare(B,y18,{Y(17,4),Y(17,8)});
    compare({a},y18,{Y(17,2),Y(17,4),Y(18,8)});
    compare({b},y18,{Y(16,256),Y(17,2),Y(17,4),Y(18,8)});
    compare({d},y18,{Y(17,8),Y(18,32)});
    for(int y:y18){
        int s=P.cells[y].s, m=1<<P.cells[y].i;
        if((s==16&&m==256)||(s==17&&(m&14))||(s==18&&(m&120)))continue;
        assert(!h(u,y));
    }
    Row r=t.entry(u,Y(17,2));
    plus_in(r,t.entry(u,Y(17,4)));
    assert(r==one);
    cout<<"PASS doubles and common incoming supports"<<endl;
    check_nu(c);

}
