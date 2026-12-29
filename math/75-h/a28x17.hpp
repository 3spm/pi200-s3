#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto X=[](int s,Id m){return cell(200,s,m);};
    List A{X(17,1),X(17,64)};
    List y; append(y,199,18,21);
    ac(A);
    direct(A,y);
    for(int x:A)for(int b:y)assert(t.entry(x,b)==zero);
    cout<<"PASS lifts through 21"<<endl;
    List rest{X(18,1),X(18,8),X(18,16)};
    append(rest,200,19,20);
    List D; append(D,200,18,21);
    direct(A,D);
    for(int x:A)for(int b:D)
        assert(t.entry(x,b)==(x==X(17,64)&&b==X(21,8)?one:zero));
    for(int x:rest)for(int b:D)assert(!h(x,b));
    cout<<"PASS doubles through 21"<<endl;
    List z; append(z,201,18,19);
    direct({A[0]},z);
    for(int b:z)
        assert(t.entry(A[0],b)==(b==cell(201,19,2)||b==cell(201,19,4)?one:zero));
    for(int x:rest)for(int b:z)assert(!h(x,b));
    cout<<"PASS eta through 19"<<endl;
}
