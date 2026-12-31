#include "../66-hidden19/sigma_common.hpp"

namespace h30sigma {
void run(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto A=[](int s, Id i){return cell(194,s,i);};
    auto B=[](int s, Id i){return cell(193,s,i);};
    auto X=[](int s, Id i){return cell(200,s,i);};
    auto Z=[](int s, Id i){return cell(201,s,i);};
    List I={A(17,2),A(19,1),A(19,4),A(23,1),A(24,4)}, T;
    append(T,193,18,26);
    ac(I); direct(I,T);
    for(int a:I){
        assert(!h(a,B(27,8)));
        for(int b:T)for(int x:I)if(h(x,b))assert(!h(b,a));
    }
    for(int b:T){
        Row r;
        for(int j=0;j<3;++j)plus_in(r,m.entry(I[j],b));
        if(b!=B(25,8) && b!=B(26,2) && b!=B(26,8))assert(r.empty());
        assert(m.entry(I[3],b)==(b==B(25,8)||b==B(26,2) ? one : zero));
        assert(m.entry(I[4],b)==(b==B(26,8) ? one : zero));
    }
    m.column(A(17,2),201,18,12);

    I={B(26,2)};
    append(I,193,27,29);
    I.erase(find(I.begin(),I.end(),B(27,8)));
    append(I,201,26,29);
    T={X(30,1)};
    List all;
    append(all,200,27,29);
    for(int t:all){
        if(t!=X(28,2)&&t!=X(29,2)&&t!=X(29,8)&&t!=X(29,16))T.push_back(t);
    }
    direct(I,T);
    for(int x:I)for(int t:T){
        for(int a:I)if(h(a,t))assert(!h(t,x));
        assert(m.entry(x,t).empty());
    }
    for(int t:all)assert(!h(t,X(30,1)));
    m.column(Z(26,1),200,28,2);
    m.column(Z(26,2),200,28,0);
    m.column(Z(26,2),200,29,16);
    m.column(Z(27,1),200,29,8);
    cout<<"PASS sigma from grade 17 to Z18[12]"<<endl;
}
}
