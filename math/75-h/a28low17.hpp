// The map on the suspended cone of nu through 20, bottom through 22.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto V=[](int s,Id b){return cell(189,s,b);};
    auto E=[](int s,Id b){return cell(188,s,b);};
    auto P0=[](int s,Id b){return cell(193,s,b);};
    auto Q=[](int s,Id b){return cell(192,s,b);};
    auto A=[](int s,Id b){return cell(191,s,b);};
    auto set=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    auto label=[](int x){auto& q=P.cells[x];return to_string(q.n)+"."+to_string(q.s)+"/"+to_string(1<<q.i);};
    bool ok=true;
    auto table=[&](List I,List T){
        List U,W;
        for(int x:I)for(int y:T)if(h(x,y)){
            if(h(x,y)>1){cout<<"via "<<label(x)<<" "<<label(y)<<" height "<<h(x,y)<<endl;ok=false;}
            U.push_back(x);W.push_back(y);
        }
        for(List* s:{&U,&W}){
            sort(s->begin(),s->end());s->erase(unique(s->begin(),s->end()),s->end());
            for(int x:*s)for(int y:*s)if(h(x,y)){
                cout<<"chain "<<label(x)<<" "<<label(y)<<endl;ok=false;
            }
        }
    };
    auto row=[&](const List& I,List T,List expected,List skip=List{}){
        for(int x:I)if(find(skip.begin(),skip.end(),x)==skip.end()){
            Row r;
            for(int y:T)if(h(x,y)<=2)plus_in(r,m.entry(x,y));
            if(find(expected.begin(),expected.end(),x)!=expected.end())plus_in(r,one);
            if(!r.empty()){
                ok=false;
                cout<<"bad row "<<label(x)<<" -> ";
                for(int y:T)cout<<label(y)<<" ";
                cout<<" with residual size "<<r.size()<<endl;
            }
        }
    };
    int v=V(16,1),w=V(17,1),q=V(18,64);
    List I={v,w,q},O=set(188,17,21);
    table(I,O);
    for(int y:O)if(y!=E(20,16)&&y!=E(21,8)&&y!=E(21,16))row(I,{y},{});
    row(I,{E(20,16)},{w},{v});
    row(I,{E(20,16),E(21,8)},{});
    row(I,{E(21,16)},{q},{v,w});
    cout<<"Bottom through 21 "<<ok<<endl;
    I={V(18,2),V(18,4),V(18,8),V(18,64),V(19,2)};
    O=set(188,19,22);
    table(I,O);
    for(int y:O){
        List hit;
        if(y==E(21,16))hit={V(18,8),V(18,64)};
        if(y==E(22,1)||y==E(22,4))hit={V(18,8)};
        row(I,{y},hit);
    }
    O=set(188,20,23);
    table({V(19,2)},O);
    for(int y:O)row({V(19,2)},{y},y==E(23,8)?List{V(19,2)}:List{});
    cout<<"Bottom corrections "<<ok<<endl;
    // Even if the two omitted tests have longer intervals, all
    // reached outputs in the retained projection must be direct.
    I={v};append(I,189,17,19);append(I,193,17,19);
    O=set(192,17,18);
    erase(O,Q(18,8));erase(O,Q(18,64));
    for(int b:{1,2,8})O.push_back(Q(19,b));
    O.push_back(Q(20,1));
    table(I,O);for(int y:O)row(I,{y},{});
    cout<<"Early product projections "<<ok<<endl;
    I={Q(18,8),Q(18,64)};append(I,192,19,20);
    O={A(20,32),A(21,2),A(21,4)};
    table(I,O);
    row(I,{A(20,32)},{Q(18,8)});
    row(I,{A(21,2),A(21,4)},{Q(18,64)},{Q(18,8)});
    cout<<"Product through 18 "<<ok<<endl;
    I={P0(17,4),P0(17,1),P0(17,2),P0(17,64)};
    O=set(192,18,20);
    table(I,O);
    for(int y:O){
        if(y==Q(20,2)||y==Q(20,4)||y==Q(20,8))continue;
        row(I,{y},y==Q(19,16)?List{P0(17,4)}:List{});
    }
    m.column(P0(17,1),192,20,8);
    m.column(P0(17,2),192,20,2);
    m.column(P0(17,64),192,20,4);
    m.column(V(18,2),192,19,4);m.column(V(18,4),192,19,32);
    m.column(V(19,2),192,20,0);
    Id t=0;
    for(int y:P.group[200][17])if(m.entry(v,y,4)==one)t|=1<<P.cells[y].i;
    assert(t==39);
    cout<<"Product through 20 and initial symbol 39 "<<ok<<endl;
    m.column(P0(16,1),200,17,44);
    m.column(P0(16,2),200,17,0);
    m.column(P0(16,4),200,17,0);
    I={P0(18,4),P0(18,8),P0(19,1)};
    O=set(192,19,21);
    table(I,O);
    for(int y:O)if(y!=Q(21,1)&&y!=Q(21,4)&&y!=Q(21,16))row(I,{y},{});
    row(I,{Q(21,1)},{P0(18,4),P0(18,8)});
    row(I,{Q(21,16)},{P0(18,4)});
    row(I,{Q(21,4)},{P0(19,1)},{P0(18,4),P0(18,8)});
    for(int x:P.group[189][20])m.column(x,192,21,0);
    for(int x:P.group[189][21])m.column(x,192,22,0);
    for(int x:P.group[188][21])m.column(x,191,22,x==E(21,1)?8:0);
    cout<<"Pinched corrections at 21 "<<ok<<endl;
    assert(ok);
}
