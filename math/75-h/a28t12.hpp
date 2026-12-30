#include "../66-hidden19/sigma_common.hpp"
void lift12(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto Q=[](int s,Id b){return cell(197,s,b);};
    auto T=[](int s,Id b){return cell(198,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto set=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    auto sum=[&](int x,List O){
        Row r;
        for(int y:O)plus_in(r,t.entry(x,y));
        return r;
    };
    assert(P.group[198][12].size()==1&&P.group[198][13].size()==3);
    assert(P.group[197][19].size()==4);
    // The sole excluded input through 13.
    List U=set(198,13,15);
    direct(U,{Q(16,64)});
    for(int x:U)assert(t.entry(x,Q(16,64))==(x==T(13,2)?one:zero));
    // A common projection through 18, retaining bit 1 at 19.
    int a=T(12,1),b=T(13,1),d=T(13,4),i=T(14,2),j=T(14,16),k=T(14,32),l=T(16,2);
    List I={a,b,d,i,j,k,l},O=set(197,13,18);
    O.push_back(Q(19,1));
    ac(I);direct(I,O);
    for(int x:I){
        assert(sum(x,{Q(17,4),Q(19,1)})==zero);
        assert(sum(x,{Q(18,4),Q(18,8)})==(x==a||x==j?one:zero));
        for(int y:O){
            if(y==Q(17,4)||y==Q(19,1)){
                if(x==a||x==b)continue;
                assert(t.entry(x,y)==(x==i?one:zero));
            }else if(y==Q(18,4)||y==Q(18,8)){
                if(x==a||x==b||x==j)continue;
                assert(t.entry(x,y)==(x==l?one:zero));
            }else if(y==Q(18,16)){
                if(x==a||x==b||x==i||x==j)continue;
                assert(t.entry(x,y)==(x==k?one:zero));
            }else{
                assert(t.entry(x,y)==(y==Q(17,32)&&(x==a||x==j)?one:zero));
            }
        }
    }
    I={T(14,4),T(16,2),T(16,64)};
    ac(I);direct(I,O);
    for(int x:I){
        assert(sum(x,{Q(18,4),Q(18,8)})==zero);
        for(int y:O){
            if(y==Q(18,4)||y==Q(18,8)||y==Q(18,16)){
                if(x!=I[0])assert(t.entry(x,y)==((x==I[2])==(y==Q(18,16))?one:zero));
            }else assert(t.entry(x,y)==zero);
        }
    }
    auto lift=[&](int x,int s,Id goal){
        auto p=P.cells[x];
        List D=set(p.n-1,p.s+1,s);
        direct({x},D);
        for(int y:D)assert(t.entry(x,y)==(P.cells[y].s==s&&((goal>>P.cells[y].i)&1)?one:zero));
    };
    lift(T(16,16),19,6);
    lift(T(16,128),19,4);
    lift(T(17,1),19,12);
    cout<<"PASS lifts through 19 in degree 198"<<endl;
    // Three corrections and their eta images through 18.
    I={T(15,4),T(16,128),T(16,1024)};
    O=set(197,16,20);append(O,199,16,18);
    ac(I);direct(I,O);
    for(int x:I){
        assert(sum(x,{Q(19,4),Q(20,8)})==(x==I[0]?one:zero));
        for(int y:O){
            if(y==Q(19,4)||y==Q(20,8)){
                if(x!=I[0])assert(t.entry(x,y)==(x==I[1]?one:zero));
            }else{
                bool bit=(x==I[0]&&y==Y(18,16))||(x==I[1]&&y==Y(18,32))||(x==I[2]&&y==Y(17,8));
                assert(t.entry(x,y)==(bit?one:zero));
            }
        }
    }
    // Use the same coordinates for the product and the connecting correction.
    ac({T(16,1024),X(15,64)});
    O=set(199,16,18);
    direct({T(16,1024),X(15,64)},O);
    for(int y:O)assert(t.entry(X(15,64),y)==(y==Y(17,8)||y==Y(18,32)?one:zero));
    lift(T(16,1024),21,1);
    lift(T(19,2),22,2);
    lift(T(20,2),23,6);
    lift(T(19,8),23,8);
    cout<<"PASS normalizations at Q20, Q21, Q22 and Q23"<<endl;
}
