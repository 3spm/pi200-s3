#include "../66-hidden19/sigma_common.hpp"
namespace h30r26 {
void run(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto W=[](int s,Id b){return cell(202,s,b);};

    // All source inputs in grades s and s+1. Exclude units already
    // forced zero by the second differential from s.
    auto read=[&](int s,List excluded,int test,List expected){
        List a;
        append(a,201,s,s+1);
        for(int i:excluded)a.erase(find(a.begin(),a.end(),i));
        direct(a,{test});
        for(int i:a)assert(m.entry(i,test)==
            (find(expected.begin(),expected.end(),i)==expected.end()?zero:one));
        for(int i:expected)assert(find(a.begin(),a.end(),i)!=a.end());
    };
    assert(P.group[201][26].size()==2 && P.group[201][27].size()==4);
    assert(P.group[201][28].size()==4 && P.group[201][29].size()==5);
    assert(P.group[201][30].size()==5);
    read(26,{},X(28,2),{Z(26,1)});
    read(26,{Z(26,1)},X(29,16),{Z(26,2)});
    read(27,{},X(29,8),{Z(27,1)});
    read(27,{Z(27,1)},X(30,16),{Z(27,8)});
    read(27,{Z(27,1)},X(30,32),{Z(27,4)});
    read(28,{},X(30,64),{Z(28,8)});
    read(29,{},X(31,2),{Z(29,1)});
    read(29,{Z(29,1)},X(32,256),{Z(30,1),Z(30,8)});
    read(29,{Z(29,1)},X(32,1),{Z(30,1)});
    read(29,{Z(29,1)},X(32,64),{Z(29,2),Z(29,4),Z(30,8)});
    read(30,{},X(32,1),{Z(30,1)});
    read(30,{},X(32,8),{Z(30,1),Z(30,2)});
    read(30,{},X(32,64),{Z(30,8)});

    auto incoming=[&](int a,int s,int j,Id msk){
        List v;append(v,201,s+1,j);
        direct({a},v);
        for(int i=s+1;i<=j;++i)m.column(a,201,i,i==j?msk:0);
    };
    incoming(W(24,1),24,27,2);
    incoming(W(24,32),24,28,1);
    incoming(W(25,1),25,28,5);
    incoming(W(26,2),26,28,3);
    incoming(W(27,1),27,29,6);
    incoming(W(27,2),27,29,16);

    int x=X(27,2);
    List v;
    append(v,199,28,31);
    append(v,200,28,30);
    append(v,201,28,29);
    direct({x},v);
    for(int j=28;j<=31;++j)m.column(x,199,j,j==31?32:0);
    for(int j=28;j<=30;++j)m.column(x,200,j,j==30?32:0);
    for(int j=28;j<=29;++j)m.column(x,201,j,j==29?8:0);
    m.column(Y(31,32),200,32,0);
    cout<<"PASS R from 26 through 30"<<endl;
}
}
