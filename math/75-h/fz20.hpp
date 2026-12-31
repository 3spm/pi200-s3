#include "sigma_common.hpp"
namespace fz {
using namespace sigma;
int X(int s,Id b){return cell(200,s,b);}
int Z(int s,Id b){return cell(201,s,b);}
int st(int n,int s,Id b){
    int y=P.index(n+4,s+3,P.nn[n+4][s+3]+countr_zero(b));
    assert(has_single_bit(b)&&P.stable[y]);return y;
}
int U(int s,Id b){return st(196,s,b);}
int V(int s,Id b){return st(197,s,b);}
List block(int n,int a,int b,bool stable){
    List v;
    for(int s=a;s<=b;++s)for(int x:P.group[n][s])if(P.stable[x]==stable)v.push_back(x);
    return v;
}
void insert(List& l,const List& r){l.insert(l.end(),r.begin(),r.end());}
void initial(const Computation& c,bool kappa){
    MatrixTest t{c};
    for(int x:{X(18,2),X(18,4)})for(int y:block(201,20,20,true))assert(!h(x,y));
    List I{Z(19,8),Z(19,16)},O{X(23,2),X(23,16),U(20,1),U(20,2),U(20,4),U(20,8)};
    insert(I,block(201,20,22,false));insert(I,block(201,20,22,true));
    insert(O,block(200,21,22,true));
    direct(I,O);
    for(int x:I)for(int k:O)if(h(x,k))for(int y:O)for(int l:I)if(h(l,y))assert(!h(y,x));
    Row p=t.entry(Z(20,1),X(23,16)), a=t.entry(Z(19,8),X(23,16));
    Row r=t.entry(V(17,1),U(19,64)), s=t.entry(V(17,1),U(20,2));
    Row u=t.entry(V(17,1),U(20,8)), b=t.entry(Z(20,8),U(20,2));
    Row w=t.entry(Z(20,16),U(20,2)), j=t.entry(Z(20,1),U(20,2)), v8=t.entry(V(18,8),U(20,8));
    if(kappa)assert(b==one&&w==one&&j==zero&&v8==zero);
    for(int y:block(200,22,22,false))assert(!h(Z(20,8),y));
    for(int y:block(200,22,22,true))assert(!h(Z(20,8),y));
    for(int x:I)for(int y:O){
        bool pair=x==Z(20,1)||x==Z(20,4),v=x==V(17,1);
        Row q;
        if(y==X(23,2)&&pair)q=one;
        if(y==X(23,16)){
            if(x==Z(19,8))q=a;
            if(x==Z(19,16)||x==Z(20,8)||x==Z(20,16))q=one;
            if(pair)q=p;
        }
        if(y==U(19,2)&&v)q=one;
        if(y==U(19,16)&&(x==Z(19,16)||pair||x==Z(20,16)))q=one;
        if(y==U(19,64)&&v)q=r;
        if(y==U(20,2)){
            if(v||x==V(17,2))q=s;
            if(x==Z(20,8))q=b;
            if(x==Z(20,16))q=w;
            if(x==Z(19,16)){q=w;plus_in(q,b);}
            if(pair)q=j;
        }
        if(y==U(20,4)&&x==V(18,8))q=one;
        if(y==U(20,8)&&v)q=u;
        if(y==U(20,8)&&x==V(18,8))q=v8;
        assert(t.entry(x,y)==q);
    }
    cout<<"PASS initial calibrated rows, raw lengths "<<a.size()<<" "<<b.size()<<endl;
}
}
#ifndef FZ_LONG
void check(const Computation& c){fz::initial(c,true);}
#endif
