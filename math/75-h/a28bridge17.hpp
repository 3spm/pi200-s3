// Bottom and top constraints on the two successive cones of nu.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto E=[](int s,Id b){return cell(188,s,b);};
    auto N=[](int s,Id b){return cell(187,s,b);};
    auto B=[](int s,Id b){return cell(186,s,b);};
    auto A=[](int s,Id b){return cell(191,s,b);};
    auto Q=[](int s,Id b){return cell(192,s,b);};
    auto D=[](int s,Id b){return cell(190,s,b);};
    auto set=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    auto label=[](int x){auto& q=P.cells[x];return to_string(q.n)+"."+to_string(q.s)+"/"+to_string(1<<q.i);};
    bool ok=true;
    auto table=[&](List I,List T){
        direct(I,T);
        for(int x:I)for(int y:T)if(h(x,y))
            for(int z:T)assert(!h(x,z)||!h(y,z));
    };
    auto row=[&](const List& I,List T,List expected,List skip=List{}){
        for(int x:I)if(find(skip.begin(),skip.end(),x)==skip.end()){
            Row r;
            for(int y:T)plus_in(r,m.entry(x,y));
            if(find(expected.begin(),expected.end(),x)!=expected.end())plus_in(r,one);
            if(!r.empty()){
                ok=false;
                cout<<"bad row "<<label(x)<<" -> ";
                for(int y:T)cout<<label(y)<<" ";
                cout<<" with residual size "<<r.size()<<endl;
            }
        }
    };
    m.column(N(24,1),186,26,6);
    m.column(N(24,2),186,26,0);
    m.column(E(22,2),187,24,2);
    m.column(E(24,2),187,26,2);
    List I=set(188,22,27);
    table(I,{N(24,2),N(26,2),N(27,4),N(27,16),N(28,1),N(28,2),N(28,8)});
    row(I,{N(24,2)},{E(22,2)});
    row(I,{N(27,4)},{E(25,4)},{E(22,2)});
    row(I,{N(27,16)},{E(24,1)},{E(22,2),E(25,4)});
    List gone{E(22,2),E(25,4),E(24,1)};
    row(I,{N(28,2)},{E(23,2),E(23,4)},gone);
    row(I,{N(26,2)},{E(22,1),E(23,2),E(23,4),E(24,2)},gone);
    // Read the last test on each pair already known to be equal.
    List skip=gone;
    for(auto [x,z]:vector<pair<int,int>>{{E(22,1),E(24,2)},{E(23,2),E(23,4)}}){
        skip.push_back(x);skip.push_back(z);
        Row v;
        for(int a:{x,z})for(int y:{N(28,1),N(28,8)})plus_in(v,m.entry(a,y));
        assert(v==(x==E(22,1)?one:zero));
    }
    row(I,{N(28,1),N(28,8)},{E(22,4)},skip);
    // Rerun with the bottom starting at 23 to read its initial symbol,
    // and the test at 24 together with the product on the cone.
    I=set(188,23,27);
    row(I,{N(27,4)},{E(25,4)});
    row(I,{N(27,16)},{E(24,1)},{E(25,4)});
    row(I,{N(28,2)},{E(23,2),E(23,4)},gone);
    for(int x:P.group[188][23])assert(!h(x,E(24,1)));
    cout<<"Bottom constraints through 28 "<<ok<<endl;
    I=set(192,21,26);
    append(I,188,23,26);
    table(I,{A(23,8),A(25,1),A(25,4),A(25,8),A(26,2),A(27,2)});
    row(I,{A(23,8)},{Q(21,2)});
    row(I,{A(25,1)},{Q(23,1)});
    row(I,{A(25,8)},{Q(21,8)},{Q(21,2),Q(23,1),E(24,1)});
    row(I,{A(25,4)},{Q(22,1),Q(22,2)});
    gone={Q(21,2),Q(23,1),Q(21,8),E(24,1)};
    row(I,{A(26,2)},{Q(22,1),Q(22,2),Q(22,8),E(23,2),E(23,4)},gone);
    gone.push_back(Q(22,8));
    row(I,{A(27,2)},{E(23,1)},gone);
    I={Q(21,1),Q(21,4),Q(21,16)};
    table(I,set(191,22,25));
    for(int y:set(191,22,25))row(I,{y},{});
    cout<<"Top constraints through 27 "<<ok<<endl;
    I=set(187,25,29);
    table(I,{B(27,4),B(28,4),B(29,4),B(29,16),B(29,32),B(30,4)});
    row(I,{B(27,4)},{N(25,4)});
    row(I,{B(28,4)},{N(25,1)},{N(25,4)});
    gone={N(25,4),N(25,1)};
    row(I,{B(29,4)},{N(26,1)},gone);
    row(I,{B(30,4)},{N(27,1)},gone);
    gone.push_back(N(26,1));gone.push_back(N(27,1));
    row(I,{B(29,16)},{N(26,4)},gone);
    gone.push_back(N(26,4));
    row(I,{B(29,32)},{N(27,2)},gone);
    cout<<"Second bottom constraints through 30 "<<ok<<endl;
    I=set(191,22,29);
    append(I,187,25,29);
    gone.push_back(N(27,2));
    // Projection off eliminated bottom units is legitimate before
    // restoring the top. They have no possible retained predecessors.
    for(int y:gone){
        for(int x:I)if(P.cells[x].n==187)assert(!h(x,y));
        erase(I,y);
    }
    List T={D(25,1),D(26,1),D(26,2),D(27,16),D(27,32),D(28,4),D(29,8),D(29,16),D(30,2)};
    table(I,T);
    row(I,{D(25,1)},{A(22,1),A(22,2)});
    for(int y:T)assert(m.entry(A(22,1),y)==m.entry(A(22,2),y));
    gone={A(22,1),A(22,2)};
    row(I,{D(26,1)},{A(23,1)},gone);
    gone.push_back(A(23,1));
    row(I,{D(26,2)},{A(22,8),A(23,2)},gone);
    for(int x:I)if(x!=A(22,8)&&x!=A(23,2)&&find(gone.begin(),gone.end(),x)==gone.end())
        assert(m.entry(x,D(28,4))==zero);
    Row p=m.entry(A(22,8),D(28,4));plus_in(p,m.entry(A(23,2),D(28,4)));
    assert(p==one);
    gone.push_back(A(22,8));gone.push_back(A(23,2));
    row(I,{D(27,16)},{A(23,4),N(25,2)},gone);
    row(I,{D(27,32)},{A(25,2),N(25,2)},gone);
    // A23[4], A25[2], N25[2] have the same coefficient.
    List trio={A(23,4),A(25,2),N(25,2)};
    gone.insert(gone.end(),trio.begin(),trio.end());
    T={D(29,8),D(29,16),D(30,2)};
    row(I,T,{A(22,4)},gone);
    Row r;
    for(int x:trio)for(int y:T)plus_in(r,m.entry(x,y));
    if(r!=one){ok=false;cout<<"bad sum of three on D29-30 size "<<r.size()<<endl;}
    cout<<"Second top constraints through 30 "<<ok<<endl;
    assert(ok);
}
