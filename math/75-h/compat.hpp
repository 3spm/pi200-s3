#include "../66-hidden19/sigma_common.hpp"
#include "a28value13.hpp"
void check(const Computation& c) {
    using namespace sigma;
    using trans13::Poly;
    trans13::Expansion e(c);
    const Poly unit{Row{}};
    auto J=[](int s,Id b){return cell(184,s,b);};
    auto L=[](int s,Id b){return cell(185,s,b);};
    auto C=[](int s,Id b){return cell(186,s,b);};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto group=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    auto row=[&](const List& xs,int y) {
        Row q;
        for(int x:xs)if(h(x,y)) {
            int d=P.degree(x,y),g=P.gap(x,y);
            assert(h(x,y)==1 && g>0 && g<=max_gap);
            assert(d>=0 && d<=c.stored_width(g));
            for(const auto& [a,r]:c.operation(x,y))
                if(a==alg.base[d])plus_in(q,r);
        }
        return e.substitute(e.row(q,false));
    };
    auto fixed=[&](const List& xs,const List& ys,const List& support) {
        direct(xs,ys);
        for(int y:support)assert(count(ys.begin(),ys.end(),y));
        for(int y:ys)
            assert(row(xs,y)==(count(support.begin(),support.end(),y)?unit:Poly{}));
    };

    auto add=trans13::sum;
    auto mul=trans13::product;
    // The five bottom prescriptions, with all later adjustments allowed.
    List low{L(12,2),L(12,4),L(12,8),L(13,2),L(13,1)};
    List early=group(184,13,18);
    early.push_back(J(19,8));
    int adj=L(16,1);
    low.push_back(adj);
    ac(low);direct(low,early);
    for(int x:low){
        for(int y:early)if(y!=J(18,32)&&y!=J(19,8))assert(!h(x,y));
        assert(row({x},J(18,32))==row({x},J(19,8)));
        for(int y:group(185,13,14))assert(!h(x,y));
    }
    fixed({adj},early,{J(18,32),J(19,8)});
    cout<<"PASS all five prescribed bottoms through 18 and bit 8 at 19"<<endl;
    const int u=C(14,2),v=C(15,4),z=C(13,4);
    const int a=L(16,2),b=L(16,8),t=L(17,1),w=L(18,1),f=L(15,16);
    vector<List> H{
        {L(12,2)}, {C(12,2)}, {L(14,1),L(14,8),L(14,16),z},
        {L(12,4)}, {L(12,8)}, {L(13,2)}, {L(13,1),C(13,1)},
        {C(12,8),z,C(13,1)}, {C(12,1)}, {C(11,1)}
    };
    List I{u,v,z};
    for(auto& U:H)for(int x:U)if(!count(I.begin(),I.end(),x))I.push_back(x);
    ac(I);
    auto first=group(185,12,15);
    List E=group(185,16,17);
    E.push_back(w);E.push_back(L(18,32));
    direct(I,first);
    for(int x:I)for(int n:{185,186})for(int y:group(n,12,15))
        if(h(x,y)){
            assert(y==f||y==C(15,16)||y==C(14,1)||y==C(15,1)||y==C(15,2));
            for(int q:E)assert(!h(y,q));
        }
    append(I,185,15,17);
    direct(I,E);
    fixed({z},first,{f});
    fixed({u},first,{});fixed({v},first,{});
    fixed({v},E,{L(17,32)});
    assert(row({u},b)==unit);
    for(int x:group(185,15,17))H.push_back(List{x});
    H.push_back(List{u}); H.push_back(List{v});
    cout<<"PASS joint projections to 15 and 16-18"<<endl;
    for(int i=0;i<(int)H.size();++i){
        const auto& U=H[i];
        Poly k=row(U,f);
        if(i!=8 && i!=9)assert(k.empty());
        for(int y:first)if(y!=f)assert(row(U,y).empty());
        auto out=[&](int y){return add(row(U,y),mul(k,row({z},y)));};
        for(int y:group(185,16,16))if(y!=a && y!=b)assert(out(y).empty());
        assert(out(b)==out(w));
        assert(out(L(17,2)).empty()&&out(L(17,8)).empty());
        if(i==7)assert(out(a)==unit);
        if(i>=2&&i<=6)assert(out(a).empty());
        if(i>=10)assert(out(a).empty()&&out(t).empty()&&out(b).empty()==(U!=List{u}));
    }
    cout<<"PASS first pivot, residual rows and equality across layers 16 and 18"<<endl;
    // Changes of the top and bottom at the final stage.
    fixed({C(15,8)},group(185,16,18),{L(18,2)});
    fixed({C(16,16)},group(185,16,18),{L(18,2),L(18,4)});
    fixed({C(16,2)},group(185,16,18),{L(18,8)});
    List pair{L(15,4),L(16,2)};
    fixed(pair,group(184,16,20),{});
    fixed(pair,E,{L(18,32)});
    assert(row(pair,J(21,1)).empty());
    fixed({L(17,8)},group(184,18,21),{J(21,2),J(21,4)});
    fixed({L(18,16)},group(184,18,21),{J(21,4)});
    for(int x:group(185,19,19))fixed({x},group(184,21,21),{});
    cout<<"PASS changes through 18 retaining a bottom extension through 21"<<endl;

    for(int x:group(185,17,17))
        fixed({x},group(184,19,19),
              x==L(17,4)?List{J(19,2),J(19,16)}:
              x==L(17,16)?List{J(19,2),J(19,4),J(19,16)}:List{});
}
