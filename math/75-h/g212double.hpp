#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto W=[](int s,int b){return cell(213,s,b);};
    auto K=[](int s,int b){return cell(212,s,b);};
    auto L=[](int s,int b){return cell(211,s,b);};
    auto P4=[](int s,int b){return cell(214,s,b);};
    auto bit=[](int x){return 1<<P.cells[x].i;};
    auto isolated=[&](const List& I,int y,int only=0){
        for(int x:I){
            assert(h(x,y)<=1);
            assert(t.entry(x,y)==(x==only?one:zero));
        }
    };
    auto avoid=[&](const List& I,int n,int s,int allow){
        for(int x:I)for(int y:P.group[n][s])if(h(x,y))assert(allow&bit(y));
    };
    int a=W(25,16),b=W(26,16),r=W(26,64);
    t.column(a,213,26,64);
    List I{a,b,W(27,4),W(27,32),W(28,8),W(28,32),W(28,64)};
    avoid(I,212,26,0);avoid(I,212,27,0);avoid(I,212,28,32);
    avoid(I,212,29,8|16|32|64);avoid(I,212,30,8|16|32);
    for(int y:{K(29,8),K(29,32),K(30,8)}){
        isolated(I,y);
        for(int x:I)if(x!=a)assert(!h(x,y));
    }
    t.column(b,212,28,32);
    t.column(W(27,4),212,29,16);
    t.column(W(27,32),212,29,64);
    t.column(W(28,8),212,30,16);
    t.column(W(28,32),212,30,32);
    t.column(W(28,64),212,30,32);
    for(int j:{1,8,16}){
        assert(!h(W(28,32),K(31,j)));
        assert(h(W(28,64),K(31,j))==1);
        assert(t.entry(W(28,64),K(31,j))==one);
    }
    for(int x:I)assert(!h(x,K(32,2)));
    cout<<"PASS lift on W25[16] through 30 and support through 32"<<endl;

    List J;append(J,212,31,34);
    int y=L(34,4),z=L(35,2);
    direct(J,{y,z});
    for(int i:J){
        bool f=i==K(31,1)||i==K(31,8)||i==K(32,2);
        bool k=i==K(31,4)||i==K(31,8)||i==K(32,1);
        assert(t.entry(i,y)==(f?one:zero));
        assert(t.entry(i,z)==(k?one:zero));
    }
    for(int u:{K(31,1),K(31,4),K(31,8),K(32,1),K(32,2)})
        for(int v:J)assert(!h(v,u));
    cout<<"PASS propagation by the two tests at 34 and 35"<<endl;

    int m=W(29,8),n=W(30,1);
    List H{m,n};append(H,212,31,32);
    List T;append(T,212,30,32);T.push_back(K(33,1));T.push_back(K(33,32));
    direct(H,T);
    for(int x:H)for(int o:T){
        bool yes=(o==K(32,8)&&(x==K(31,1)||x==m||x==n))||
                 (o==K(32,16)&&(x==K(31,4)||x==n))||
                 (o==K(33,32)&&(x==K(32,1)||x==m));
        assert(t.entry(x,o)==(yes?one:zero));
    }
    cout<<"PASS Moore lift for the double, with both auxiliary changes"<<endl;

    assert(P.group[213][26].size()==7);
    t.column(P4(24,16),213,26,32);
    List start;
    for(int x:P.group[213][26]){
        if(x!=W(26,4))start.push_back(x);
        for(int v:P.group[212][28]){
            if(v==K(28,32)&&(x==W(26,1)||x==W(26,4)))continue;
            assert(h(x,v)<=1);
            bool yes=(v==K(28,8)&&x==W(26,4))||(v==K(28,32)&&x==b);
            assert(t.entry(x,v)==(yes?one:zero));
        }
    }
    append(start,213,27,27);
    for(int v:P.group[212][29])if(!(bit(v)&(16|32|64))){
        direct(start,{v});
        for(int x:start)if(v!=K(29,1)||x!=W(26,2))assert(t.entry(x,v).empty());
    }
    t.column(W(27,4),212,29,16);
    t.column(W(27,16),212,29,32);
    t.column(W(27,32),212,29,64);
    cout<<"PASS page-three projection onto bit 1"<<endl;

    int u=W(26,8);
    for(int s=27;s<=29;++s)avoid({u},212,s,0);
    avoid({u},213,27,0);
    List V{u,W(27,1),W(27,32),W(27,128)};append(V,213,28,28);
    direct(V,{K(30,4)});isolated(V,K(30,4),W(27,1));
    List R{u,W(27,128)};append(R,213,28,30);
    direct(R,{K(31,1),K(31,16)});
    for(int x:R){
        Row e=t.entry(x,K(31,1));
        plus_in(e,t.entry(x,K(31,16)));
        assert(e==(x==u?one:zero));
    }
    cout<<"PASS the grade-31 test eliminating W26[8]"<<endl;
}
