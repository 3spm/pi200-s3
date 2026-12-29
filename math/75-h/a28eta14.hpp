#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto T=[](int s,Id m){return cell(198,s,m);};
    auto Y=[](int s,Id m){return cell(199,s,m);};
    auto X=[](int s,Id m){return cell(200,s,m);};
    int y=Y(12,2),k=Y(14,2),r=Y(16,1),s=Y(16,8);
    List B{y,k,r,s}; ac(B);
    List t18;
    append(t18,198,13,18);
    erase(t18,T(18,4));erase(t18,T(18,8));
    direct({r,s},{T(18,4),T(18,8)});
    t.column(r,198,18,8); t.column(s,198,18,4);
    direct(B,t18);
    Row p=t.entry(y,T(17,4));
    for(int w:t18)for(int x:B){
        if(x==y||x==k){
            if(w==T(18,4)||w==T(18,8))continue;
            bool hit=w==T(17,4)||w==T(18,2);
            assert(t.entry(x,w)==(hit?(x==y?p:one):zero));
        }else
            assert(t.entry(x,w)==(w==(x==r?T(18,8):T(18,4))?one:zero));
    }
    List x14;append(x14,200,13,14);direct({y},x14);
    for(int w:x14)assert(t.entry(y,w)==(w==X(14,4)?one:zero));
    cout<<"PASS lift through 18, eta product starting at X14[68]"<<endl;

    int u=X(12,2),a=X(14,2),b=X(14,64),d=X(15,64);
    List J=B;
    for(int x:{u,a,b,d})J.push_back(x);
    ac(J);
    List Ytest;
    append(Ytest,199,12,17);
    for(Id bit:{1,2,4})Ytest.push_back(Y(18,bit));
    direct(J,Ytest);
    for(int w:Ytest){
        for(int x:B){
            if(w==Y(18,4))
                assert(t.entry(x,w)==(x==y?p:x==k?one:zero));
            else if(P.cells[w].s<17||w==Y(17,1)||P.cells[w].s==18)
                assert(t.entry(x,w)==zero);
        }
        bool pair=(w==Y(17,2)||w==Y(17,4));
        assert(t.entry(a,w)==(pair?one:zero));
        assert(t.entry(b,w)==(pair||w==Y(16,256)?one:zero));
        assert(t.entry(d,w)==(w==Y(17,8)?one:zero));
        if(!pair&&w!=Y(17,8)&&w!=Y(16,256))assert(!h(u,w));
    }
    Row z=t.entry(u,Y(17,2));plus_in(z,t.entry(u,Y(17,4)));
    assert(z==one);
    cout<<"PASS double after incoming changes has zero tests 1,2,4 through Y18"<<endl;
}
