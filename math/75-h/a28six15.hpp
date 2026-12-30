#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto P0=[](int s,Id m){return cell(193,s,m);};
    auto Q=[](int s,Id m){return cell(192,s,m);};
    auto A=[](int s,Id m){return cell(191,s,m);};
    auto row=[&](const List& I,int y){
        Row z;
        for(int x:I)plus_in(z,t.entry(x,y));
        return z;
    };
    List initial{P0(14,1),P0(14,2)}, I=initial, T;
    append(I,193,15,17);
    append(T,192,15,17);
    for(Id b:{1,2,8,16,64,256})T.push_back(Q(18,b));
    direct(I,T);
    for(int y:T)if(P.cells[y].s<18)assert(row(initial,y).empty());
    auto f=[&](const List& S,Id mask){
        Row z;
        for(int y:P.group[192][18])if(mask>>P.cells[y].i&1)plus_in(z,row(S,y));
        return z;
    };
    for(Id test:{3,346}){
        assert(f(initial,test).empty());
        for(int x:I)if(P.cells[x].s>14)assert(f({x},test).empty());
    }
    cout<<"PASS U(193,14)[3] through 17 and tests 3 and 346 at 18"<<endl;
    List q,t18;
    append(q,192,15,16);append(t18,191,16,18);
    direct(q,t18);
    for(int i=0;i<6;i++){
        int x=Q(15,1<<i);
        Id c17[]={16,0,0,16,0,0},c18[]={2,6,2,4,0,0};
        t.column(x,191,17,c17[i]);
        t.column(x,191,18,c18[i]);
    }
    cout<<"PASS third kernel on U(192,15)"<<endl;
    List extra;
    append(extra,191,16,20);
    erase(extra,A(20,32));extra.push_back(A(21,1));
    for(Id b:{16,32}){
        List v{Q(15,b),Q(16,4),Q(16,8)};
        ac(v);direct(v,extra);
        for(int y:extra)assert(row(v,y).empty());
    }
    assert(!h(A(20,32),A(21,1)));
    for(int x:{Q(18,1),Q(18,2),Q(19,1)})assert(!h(x,A(21,1)));
    t.column(Q(18,1),191,20,32);
    t.column(Q(18,2),191,20,0);
    t.column(Q(18,2),191,21,4);
    t.column(Q(19,1),191,21,6);
    cout<<"PASS lifts of U(192,15)[16,32] through 21"<<endl;
}
