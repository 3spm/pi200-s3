// Recheck the ordinary tests to label the common scalar by z23.
#define check ordinary_z23
#include "z23short.hpp"
#undef check

void check(const Computation& c){
    using namespace sigma;
    ordinary_z23(c);
    MatrixTest m{c};
    auto B=[](int s,int i){return cell(194,s,i);};
    auto T=[](int s,int i){return cell(195,s,i);};
    auto plus=[](Row a,const Row& b){plus_in(a,b);return a;};
    const int x=B(23,2),p=T(23,1),q=T(23,2),r=T(23,4);
    const int a=B(25,8),d=B(26,2),b=B(28,2),e=B(28,4);
    const Row z=m.entry(cell(189,23,1),cell(188,29,4));
    assert((P.group[195][23]==List{p,q,r}));
    List I{x,p,q,r},J{a,d,b};
    append(I,194,24,27);append(I,195,24,27);
    direct(I,J);ac(J);
    for(int i:I){
        for(int j:J)if(h(i,j))for(int t:I)assert(!h(t,i));
        assert(m.entry(i,a)==(i==p?one:zero));
        assert(m.entry(i,d)==((i==x||i==q||i==r)?one:zero));
        assert(m.entry(i,b)==((i==p||i==q)?z:zero));
    }
    cout<<"PASS U194[2] three Moore tests with every later change"<<endl;
    List all;
    append(all,193,24,28);append(all,194,24,28);
    const int fix=T(25,2);
    for(int t:{q,r}){
        List L{x,t,B(25,1),B(25,2),T(24,8),fix};
        if(t==q)L.push_back(T(24,4));
        ac(L);direct(L,all);
        for(int j:all){
            Row v;
            for(int i:L)if(i!=fix)plus_in(v,m.entry(i,j));
            assert(m.entry(fix,j)==(j==e?one:zero));
            if(j!=e)assert(v==((t==q&&j==b)?z:zero));
        }
    }
    cout<<"PASS lifts for tops 2 and 4. Only possible obstruction after correction is z23 on top 2"<<endl;
}
