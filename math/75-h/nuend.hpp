// Evaluate the stable product of the connecting class from R19.
#include "../66-hidden19/sigma_common.hpp"
#include <set>
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto C=[](int s,int b){return cell(191,s,b);};
    auto D=[](int s,int b){return cell(192,s,b);};
    auto R=[](int s,int b){return cell(193,s,b);};
    auto T=[](int s,int b){return cell(195,s,b);};
    auto U=[](int s,int b){return cell(196,s,b);};
    auto V=[](int s,int b){return cell(197,s,b);};
    auto mid=[&](int i,int j){
        set<int> o;
        for(int k=0;k<(int)P.cells.size();++k)if(h(i,k)&&h(k,j))o.insert(k);
        return o;
    };
    auto has=[](const List& L,int i){return count(L.begin(),L.end(),i)!=0;};
    int x=R(19,1),a=R(22,1),b=R(22,4),u=R(24,4),w=R(26,1);
    int p=D(29,4),G=D(32,8),q=D(29,1);
    List I{x,a,b,u,w},Y;
    append(Y,192,20,28);
    ac(I);direct(I,Y);
    for(int j:Y){
        Row r=t.entry(x,j);plus_in(r,t.entry(a,j));
        if(j!=D(24,8)&&j!=D(26,8)&&j!=D(28,4))assert(r.empty());
        assert(t.entry(b,j)==(j==D(24,8)?one:zero));
        assert(t.entry(u,j)==(j==D(26,8)?one:zero));
        assert(t.entry(w,j).empty());
    }
    assert(t.entry(a,D(26,8)).empty());
    t.column(D(28,4),191,30,16);
    auto s=t.entry(U(27,1),T(30,1));
    assert(s==t.entry(w,q));
    for(int j:P.group[195][30])if(j!=T(30,1))assert(t.entry(U(27,1),j).empty());
    for(int i:I){
        assert(!h(i,D(31,1)));
        assert(h(i,q)<=1&&h(i,p)<=1);
        if(i!=x)assert(t.entry(i,q)==(i==w?s:zero));
        assert(t.entry(i,p)==((i==w||i==u)?one:zero));
        auto v=mid(i,G);
        if(has({x,a,b},i))assert(v==set<int>{R(25,2)});
        else assert(v.empty());
    }
    assert(t.entry(b,G).empty()&&t.entry(R(25,2),G).empty());
    for(int n=191;n<=193;++n)for(int k=29;k<=31;++k)
        for(int i:P.group[n][k])if(h(i,G))assert(i==D(31,1));
    cout<<"PASS normalized lift through 28 and two boundary coordinates"<<endl;

    for(int i:P.group[192][29])
        t.column(i,191,31,i==D(29,8)?16:i==D(29,16)?12:0);
    I={D(29,2),p,D(29,32)};
    append(I,192,30,32);
    Y={C(32,2),C(33,4)};
    direct(I,Y);ac(Y);
    for(int i:I){
        assert(t.entry(i,Y[0])==(i==D(29,2)?s:zero));
        assert(t.entry(i,Y[1])==(i==D(29,32)?one:zero));
    }
    assert(P.group[192][29].size()==6);
    cout<<"PASS forced zeros in the connecting class at 29"<<endl;

    // Remove the top input at 26 as in v.md, then remove 4 and 16 at 27.
    t.column(V(24,1),196,26,2);t.column(V(24,16),196,26,32);
    t.column(V(25,32),196,27,16);t.column(V(24,4),196,26,0);
    t.column(V(24,4),196,27,4);
    for(int i:P.group[196][26])t.column(i,195,28,i==U(26,8)?2:0);
    I={U(26,1),U(26,4),U(26,16),p};
    append(I,196,27,28);
    Y={T(29,1),T(29,16),T(30,4)};
    direct(I,Y); ac(Y);
    for(int i:I)for(int j:Y){
        if(j==T(30,4)&&has({U(26,1),U(26,4)},i))continue;
        bool m=(j==Y[0]&&i==U(26,1))||(j==Y[1]&&i==U(26,4))||(j==Y[2]&&i==U(26,16));
        assert(t.entry(i,j)==(m?one:zero));
    }
    cout<<"PASS early top changes through 27"<<endl;

    int i=U(27,2),j=U(27,8),z=U(27,1);
    int H=U(28,16),K=U(29,4),L=U(28,4),A=T(29,32),B=T(30,8),E=T(31,2),F=T(34,1);
    Row e=t.entry(K,F);
    I={p,i,j,z};append(I,196,28,33);append(I,192,30,33);
    I.erase(find(I.begin(),I.end(),D(31,1)));
    Y={A,T(30,1),B,T(30,2),T(30,16),E,T(33,2),F};
    List main{p,i,j,z,U(28,1),L,U(29,1),G};
    ac(main);
    for(int v:I)for(int r:main)assert(!h(v,r));
    for(int v:Y)for(int r:main)assert(!h(v,r));
    for(int v:Y)for(int r:Y)if(h(v,r))
        assert((v==A&&(r==E||r==F))||(v==B&&r==F));
    for(int v:I)for(int r:Y){
        set<int> M;
        if(r==E&&v==i)M={A,K};
        if(r==E&&v==j)M={A,H};
        if(r==F&&v==p)M={D(30,16),B,R(33,1)};
        if(r==F&&v==i)M={A,B,K};
        if(r==F&&v==j)M={H,A};
        if(h(v,r)>1||!M.empty())assert(h(v,r)==2&&mid(v,r)==M);
        if(r==T(33,2)&&v==z)continue;
        if(r==T(30,1)&&v==z)continue;
        if(r==F&&(v==U(29,1)||v==U(28,1)||v==L||v==H||v==K))continue;
        if(!M.empty())continue;
        bool hit=(r==A&&(v==i||v==j))||(r==B&&(v==p||v==i))||
            (r==T(30,2)&&v==U(28,1))||(r==T(30,16)&&(v==j||v==L))||
            (r==E&&has({U(28,1),H,K,L},v))||(r==T(33,2)&&(v==p||v==U(29,1)))||
            (r==F&&v==G);
        assert(t.entry(v,r)==(hit?one:zero));
    }
    assert(t.entry(A,E)==one&&t.entry(A,F)==e);
    assert(t.entry(B,F).empty()&&t.entry(H,F)==e);
    assert(t.entry(p,R(33,1)).empty());
    assert(t.entry(D(30,16),F,1).empty());
    assert(t.entry(p,B,1).empty());
    cout<<"PASS all top rows, intervening cells and the common carry"<<endl;
}
