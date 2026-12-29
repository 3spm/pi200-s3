#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto second=[&](int n,int s,vector<Id> cols){
        assert(P.group[n][s].size()==cols.size());
        for(int x:P.group[n][s])t.column(x,n-1,s+2,cols[P.cells[x].i]);
    };
    second(210,35,{0,8,0,16,0,64,0,64,64});
    second(210,34,{128,192,128,2});
    second(211,33,{0,16,80,4});
    cout<<"PASS stable second images and kernel on the kappa test"<<endl;
    int a=cell(210,33,4), b=cell(210,33,16),
        u=cell(210,34,1), v=cell(210,34,2), w=cell(210,34,4);
    int U=cell(210,35,32), V=cell(210,35,256), W=cell(210,35,128),
        A=cell(209,36,8), B=cell(209,37,32);
    List I,O{U,V,W,A,B};
    append(I,210,33,36);
    append(I,211,33,34);
    direct(I,O);
    ac(O);
    for(int x:I)for(int y:O){
        if(x==a && y==B)continue;
        bool bit = (x==a && y==A) || (x==b && y==W) ||
                   (x==u && y==U) || (x==v && (y==V || y==B)) ||
                   (x==w && (y==W || y==B));
        if(P.degree(x,y)<0){assert(!bit);continue;}
        assert(t.entry(x,y)==(bit?one:zero));
    }
    cout<<"PASS common projections through 37 with Moore top through 35"<<endl;
    // Add the top null for the equality eta x = 2z.  Inputs from
    // stem 211 are independent for the null of 2x and for z.
    int H=cell(211,36,4), R=cell(210,35,4), r=cell(211,33,8);
    O.push_back(H);
    O.push_back(R);
    append(I,211,35,35);
    append(I,212,33,35);
    direct(I,O);
    ac(O);
    for(int x:I){
        if(x!=r)assert(t.entry(x,H)==(x==w?one:zero));
        if(P.cells[x].n==211)assert(t.entry(x,R)==(x==r?one:zero));
    }
    assert(t.entry(r,H)==t.entry(a,B));
    cout<<"PASS eta x has no half on [33,36] for a fourth source of kappa"<<endl;
    second(216,35,{16,640,0,640,32,0,0,0,0});
    second(216,36,{0,0,0,0,0,48,0,0});
    t.column(cell(216,35,128),215,38,5);
    int e=cell(215,38,1), f=cell(216,36,64);
    for(int x:P.group[216][35])for(int y:{e,f}){
        assert(h(x,y)<=1);
        assert(t.entry(x,y)==(x==cell(216,35,128)?one:zero));
    }
    cout<<"PASS third image of S(216,35)[128] and its primary double test"<<endl;
}
