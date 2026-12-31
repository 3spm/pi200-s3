#include "../66-hidden19/sigma_common.hpp"
void terminal27(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto U=[](int s,int b){return cell(196,s,b);};
    auto V=[](int s,int b){return cell(197,s,b);};
    auto W=[](int s,int b){return cell(198,s,b);};
    for(int x:P.group[196][26]){
        Id m=(x==U(26,2)?32:x==U(26,4)?16:0);
        t.column(x,197,27,m);
    }
    t.column(W(25,2),197,27,32);
    List I{V(27,16),V(27,32)};
    append(I,197,28,30);
    int y=U(31,8);
    direct(I,{y});
    for(int x:I)assert(t.entry(x,y)==(x==V(27,16)?one:zero));
    cout<<"PASS terminal eta image and fourth obstruction at 31"<<endl;
}

void check(const Computation& c){
    terminal27(c);
    using namespace sigma;
    MatrixTest t{c};
    auto U=[](int s,int b){return cell(196,s,b);};
    auto V=[](int s,int b){return cell(197,s,b);};
    auto W=[](int s,int b){return cell(198,s,b);};
    auto A=[](int s,int b){return cell(199,s,b);};
    assert(P.group[198][20].size()==6 && P.group[199][18].size()==2);
    t.column(A(18,1),198,20,48);
    t.column(A(18,2),198,20,32);
    for(int n:{197,198})for(int x:P.group[n][19])
        for(int y:P.group[198][20])if(P.cells[y].i<4)assert(t.entry(x,y).empty());
    auto tab=[&](List I,List T,vector<pair<int,int>> terms){
        direct(I,T);
        if(T.size()<=4)ac(T);
        for(int x:I)for(int y:T){
            if(x==W(20,1)&&(y==V(24,2)||y==V(25,4)||y==V(27,1)))continue;
            if((x==W(21,1)||x==U(23,4))&&y==V(27,1))continue;
            assert(t.entry(x,y)==(count(terms.begin(),terms.end(),make_pair(x,y))?one:zero));
        }
        for(auto [x,y]:terms)assert(count(I.begin(),I.end(),x)&&count(T.begin(),T.end(),y));
    };
    List I;
    append(I,198,20,23);
    tab(I,{V(22,16)},{{W(20,2),V(22,16)},{W(20,8),V(22,16)}});
    tab(I,{V(23,1),V(24,8)},{{W(20,1),V(23,1)},{W(20,4),V(24,8)}});
    cout<<"PASS possible inputs at 20 and second images"<<endl;
    I.clear();
    append(I,198,19,26);I.push_back(U(23,4));append(I,196,24,26);
    List T{V(23,1),V(24,2),V(25,4),V(27,1)};
    tab(I,T,{{W(20,1),V(23,1)},
             {W(21,1),V(24,2)},{W(21,2),V(24,2)},
             {W(20,8),V(25,4)},{W(21,2),V(25,4)},
             {U(23,4),V(25,4)},{U(25,2),V(27,1)}});
    for(int x:I)for(int y:{W(20,1),W(20,8),W(21,1),W(21,2),U(23,4),U(25,2)})assert(!h(x,y));
    for(int x:T)for(int y:{W(20,1),W(20,8),W(21,1),W(21,2),U(23,4),U(25,2)})assert(!h(x,y));
    // A connecting change from stable grades 18 through 20.
    for(int s=18;s<=19;++s)for(int x:P.group[197][s]){
        assert(!h(x,W(20,8)));
        assert(!h(x,W(20,1)));
    }
    for(int x:P.group[198][19])for(int y:{W(20,8),W(20,1)})assert(!h(x,y));
    for(int x:P.group[199][18])for(int y:{W(20,8),W(20,1)})assert(!h(x,y));
    cout<<"PASS extension from grade 23 and lower null corrections"<<endl;
    // The correction at 24 and the second images have no path
    // to this input, in the same stable diagram.
    for(int n:{195,196,197})
        for(int s=n==196?22:20;s<25;++s)
            for(int x:P.group[n][s])assert(!h(x,U(25,2)));
    cout<<"PASS simultaneous cone tests to filtration 27"<<endl;

    I={U(24,4)};append(I,196,25,26);T.clear();append(T,197,25,27);
    tab(I,T,{{U(24,4),V(25,16)},{U(25,4),V(26,8)},
             {U(25,2),V(27,1)},{U(25,2),V(27,8)},
             {U(26,2),V(27,32)},{U(26,4),V(27,16)}});
    for(int x:I)for(int y:T)if(h(x,y))assert(t.entry(x,y)==one);
    I={V(25,16),V(26,8)};append(I,197,27,27);
    T.clear();append(T,198,26,28);
    direct(I,T);
    for(int x:I)for(int y:T)assert(t.entry(x,y)==((x==V(27,1)&&y==W(28,4))?one:zero));
    for(int x:I)for(int y:T)if(h(x,y))assert(t.entry(x,y)==one);
    for(int x:{V(25,16),V(26,8)})assert(!h(x,V(27,1)));
    cout<<"PASS twice taking the right product"<<endl;

    I.clear();append(I,199,22,27);
    int y=W(28,4);
    assert(t.entry(A(22,1),W(24,8))==one);
    for(int x:I)if(x!=A(22,1)){
        assert(!h(x,W(24,8)));
        assert(h(x,y)<=1);
        assert(t.entry(x,y)==(x==A(23,2)?t.entry(W(21,1),V(27,1)):zero));
    }
    for(int s=24;s<=27;++s)for(int x:P.group[198][s])assert(!h(A(23,2),x));
    for(int s=24;s<28;++s)t.column(A(23,2),198,s,0);
    for(int v:P.group[198][28])if(v!=y)assert(!h(A(23,2),v));
    cout<<"PASS fifth and sixth entries agree"<<endl;
}
