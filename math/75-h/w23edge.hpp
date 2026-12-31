// Both windows use the same original unit labels from grade 26 up.
#include "../66-hidden19/sigma_common.hpp"
namespace w23edge {
using namespace sigma;
int U(int n,int s,int b) {return cell(n,s,b);}
int X(int s,int b){return U(200,s,b);}
int Z(int s,int b){return U(201,s,b);}
int W(int s,int b){return U(202,s,b);}
int V(int s,int b){return U(203,s,b);}
Row plus(Row x, const Row& y){plus_in(x,y);return x;}
void joint(const List& I,const List& O) {
    direct(I,O);
    for(int i:I)for(int j:O)if(h(i,j)){
        for(int k:I)assert(!h(k,i));
        for(int k:O)assert(!h(k,i));
    }
}
void span(List& a,int n,int s,int t){
    for(int j=s;j<=t;j++)for(int x:P.group[n][j]){
#ifdef EDGE_MIXED
        if(P.stable[x])continue;
#endif
        a.push_back(x);
    }
}
void eta(const Computation& c) {
    MatrixTest m{c};
    List inputs{Z(31,2)},o;
    span(inputs,201,32,33);span(inputs,203,31,32);
    span(o,202,32,33);o.push_back(W(34,256));
    // Test on the bottom first.
    List B{Z(31,2)};
    span(B,201,32,33);
    joint(B,{X(34,1),X(34,4)});
    for(int i:B)for(int b:{1,4})
        assert(m.entry(i,X(34,b))==(i==Z(32,b==1?1:16)?one:zero));
    joint(inputs,{W(33,1),W(34,256)});
    for(int i:inputs){
        assert(m.entry(i,W(33,1))==(i==V(31,4)?one:zero));
        if(i!=V(31,4))assert(m.entry(i,W(34,256))==(i==Z(33,1)?one:zero));
    }
#ifndef EDGE_MIXED
    // Null through 33, retaining the bit at 34.
    B.push_back(V(31,1));
    joint(B,o);
    for(int i:B)for(int j:o){
        bool t=(i==Z(31,2)||i==V(31,1))&&j==W(33,4);
        t|=i==Z(32,16)&&j==W(33,64);
        t|=i==Z(33,1)&&j==W(34,256);
        assert(m.entry(i,j)==(t?one:zero));
    }
#endif
    cout<<"PASS eta tests for Z31[2] on W33[1] and W34[256]"<<endl;
}
#ifndef EDGE_MIXED
void sphere(const Computation& c){
    MatrixTest m{c};
    int a=W(23,2),b=W(24,2),d=W(26,2),f=W(27,1),g=W(27,2);
    List L{a,b,d,f,g},T;
    append(T,201,24,29);
    // Only reached outputs occur in the upward closure.
    ac(L);direct(L,T);
    auto l=m.entry(a,Z(28,1));
    for(int i:L){
        for(int j:T){
            Row r=zero;
            if(j==Z(27,2))r=i==a?plus(l,one):i==b?one:zero;
            if(j==Z(28,1))r=i==a?l:i==b||i==d?one:zero;
            if(j==Z(28,2))r=i==a||i==d?one:zero;
            if(j==Z(29,16))r=i==d||i==g?one:zero;
            if(j==Z(29,2)||j==Z(29,4)){
                if(i==a||i==b||i==d)continue;
                r=i==f?one:zero;
            }
            assert(m.entry(i,j)==r);
        }
        assert(plus(m.entry(i,Z(29,2)),m.entry(i,Z(29,4)))==(i==a||i==d?one:zero));
    }
    List I{a};append(I,202,24,32);
    List O{Z(27,2),Z(28,2),Z(28,4),Z(30,4),Z(30,16),Z(31,2),Z(33,1)};
    joint(I,O);
    auto u=m.entry(a,Z(30,4)),v=m.entry(b,Z(30,4)),w=m.entry(d,Z(30,16));
    for(int i:I){
        bool A=i==a,C=i==W(25,1),D=i==d,F=i==W(26,1);
        bool B=i==W(24,1)||i==b||i==W(24,4);
        vector<Row> r{A?plus(one,l):B?one:zero,A||D?one:zero,C?one:zero,
                     A?u:B?v:C?one:zero,A||D?w:F?one:zero,A||F?one:zero,zero};
        for(int j=0;j<7;j++)assert(m.entry(i,O[j])==r[j]);
        assert(!h(i,Z(33,1)));
    }
    List E{W(26,1),W(28,1),W(29,1)},D;
    append(D,201,27,31);
    ac(E);joint(E,D);
    for(int i:E)for(int j:D){
        bool t=i==E[0]&&(j==Z(30,16)||j==Z(31,1)||j==Z(31,2));
        t|=i==E[1]&&j==Z(31,1);
        t|=i==E[2]&&j==Z(31,16);
        assert(m.entry(i,j)==(t?one:zero));
    }
    List A;append(A,201,30,31);
    List Q{X(32,1),X(32,8),X(32,64),X(33,32),X(33,64)};
    for(int j=0;j<3;++j){
        joint(A,{Q[j]});
        int x=Z(30,j==0?1:j==1?2:8);
        for(int i:A)assert(m.entry(i,Q[j])==(i==x?one:zero));
        A.erase(find(A.begin(),A.end(),x));
    }
    A.clear();append(A,201,31,32);
    joint(A,{Q[3],Q[4]});
    for(int i:A)for(int j:{3,4})assert(m.entry(i,Q[j])==(i==Z(31,j==3?4:8)?one:zero));
    // The fourth obstruction removes 8 at 29.
    A={Z(29,8)};append(A,201,30,32);
    joint(A,{X(32,1),X(33,8)});
    for(int i:A){
        assert(m.entry(i,X(32,1))==(i==Z(30,1)?one:zero));
        assert(m.entry(i,X(33,8))==(i==Z(30,1)||i==Z(29,8)?one:zero));
    }
    cout<<"PASS W23[2] lift and simultaneous obstruction tests at Z30, Z31 and Z33"<<endl;
}
#else
void mixed(const Computation& c){
    MatrixTest m{c};
    auto S=[](int n,int s,unsigned b){
        int x=P.index(n,s+2,P.nn[n][s+2]+countr_zero(b));
        assert(P.stable[x]);return x;
    };
    List I{Z(31,2)};span(I,201,32,34);
    for(int s=31;s<=35;++s)for(int i:P.group[201][s])if(P.stable[i])I.push_back(i);
    List O{X(34,1),X(34,4),S(200,31,2),S(200,32,1),S(200,34,2)};
    List piv{Z(32,1),Z(32,16),S(201,29,1),S(201,30,1)};
    joint(I,O);
    for(int i:I){
        for(int j=0;j<4;j++)assert(m.entry(i,O[j])==(i==piv[j]?one:zero));
        if(count(piv.begin(),piv.end(),i)||i==Z(33,1))continue;
        assert(m.entry(i,O.back())==(i==Z(31,2)?one:zero));
    }
    for(int i:P.group[200][33])if(P.stable[i])assert(m.entry(Z(31,2),i).empty());
    cout<<"PASS R applied to Z31[2] with the eta test zero cannot vanish through X34"<<endl;
}
#endif
}
void check(const Computation& c){
    w23edge::eta(c);
#ifdef EDGE_MIXED
    w23edge::mixed(c);
#else
    w23edge::sphere(c);
#endif
}
