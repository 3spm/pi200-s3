#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto W=[](int s,Id b){return cell(202,s,b);};
    assert(P.group[201][33].size()==6 && P.group[201][34].size()==6);
    assert(P.group[201][35].size()==9 && P.group[201][36].size()==5);
    // Raw Z cycles and their incoming representatives.
    m.column(W(31,4),201,33,56);
    m.column(W(32,4),201,34,2);
    for(Id b:{8,16,32}){
        m.column(W(31,b),201,33,0);
        for(int y:P.group[201][34])if(bit(y)!=2){
            assert(h(W(31,b),y)<=1);
            Id expected=b==8?8:b==16?32:48;
            assert(m.entry(W(31,b),y)==((expected&bit(y))?one:zero));
        }
    }
    assert(h(Z(33,32),X(36,32))<=1);
    assert(m.entry(Z(33,32),X(36,32))==one);
    for(int z:P.group[201][35])if(!(bit(z)&20)){
        for(Id b:{2,64}){
            assert(h(z,X(38,b))<=1);
            assert(m.entry(z,X(38,b))==((bit(z)==128 && b==64)?one:zero));
        }
    }
    for(int z:P.group[201][36])for(Id b:{2,64}){
        assert(h(z,X(38,b))<=1);
        assert(m.entry(z,X(38,b))==(bit(z)==1?one:zero));
    }
    m.column(W(34,16),201,36,4);
    m.column(W(34,2),201,36,22);
    m.column(W(33,64),201,35,0);
    m.column(W(33,64),201,36,24);
    cout<<"PASS high raw cycle tests and incoming columns"<<endl;
    // Cone of eta. Keep the initial auxiliary coordinate zero.
    List U{X(30,1),X(30,2)};
    for(int x:U)for(int t:{31,32})for(int z:P.group[201][t])assert(!h(x,z));
    for(int x:P.group[200][31])for(int z:P.group[201][32])assert(!h(x,z));
    for(int x:P.group[200][35])m.column(x,201,36,0);
    // Joint projection of all possible later inputs to the quotient at 35.
    for(int n:{200,202})append(U,n,31,34);
    List D{Z(35,1),Z(35,2)};
    direct(U,D);
    m.column(W(32,1),201,34,0);
    assert(m.entry(W(32,1),Z(35,2))==one);
    for(int x:U)for(int z:D){
        bool active=(x==W(32,1) || x==W(31,32) || x==X(32,1));
        assert(bool(h(x,z))==active);
        if(active)assert(m.entry(x,z)==m.entry(W(32,1),z));
    }
    cout<<"PASS eta product through 32 and common boundary projection at 35"<<endl;
}
