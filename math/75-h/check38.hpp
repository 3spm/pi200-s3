// Include after a28T14.hpp in the same placement.
void check38(const Computation& c) {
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
    int z=cell(201,14,4),a=L(12,2),b=C(12,2),u=C(14,1),v=C(15,4);
    // Start the bottom lift in this placement, keeping 13 and 14 empty.
    List early=group(184,13,18);
    early.push_back(J(19,8));
    int adj=L(16,1);
    ac({a,adj});
    direct({a,adj},early);
    for(int x:{a,adj})for(int y:early)
        if(y!=J(18,32)&&y!=J(19,8))assert(!h(x,y));
    assert(row({a},J(18,32))==row({a},J(19,8)));
    fixed({adj},early,{J(18,32),J(19,8)});
    for(int n:{185,186})for(int y:group(n,13,14))
        for(int x:{a,b})assert(!h(x,y));
    fixed({L(17,4)},group(184,18,19),{J(19,2),J(19,16)});
    fixed({L(17,16)},group(184,18,19),{J(19,2),J(19,4),J(19,16)});
    cout<<"PASS the bottom lift through 18 and common obstruction bit at 19"<<endl;
    // The one entry on the pinch is the complement of the incoming test.
    List E=group(200,15,18);
    direct({z},E);
    for(int y:E)if(y!=X(18,8))assert(row({z},y).empty());
    assert(trans13::sum(row({z},X(18,8)),row({b},L(16,2)))==unit);
    List B{L(14,1),L(14,8),L(14,16),C(13,4)};
    for(int x:{a,b,u,v})fixed({x},group(185,13,15),{});
    fixed(B,group(185,13,15),{});
    for(int x:B)
        fixed({x},group(185,13,15),x==L(14,16)||x==C(13,4)?List{L(15,16)}:List{});
    List I=B;
    for(int x:{a,b,u,v})I.push_back(x);
    ac(I);
    for(int x:I)for(int n:{185,186})for(int y:group(n,13,15))
        if(h(x,y))assert(y==L(15,16)||y==C(15,16));
    append(I,185,15,17);
    E=group(185,16,17);
    E.push_back(L(18,1));E.push_back(L(18,32));
    direct(I,E);
    for(int y:E)for(int x:{L(15,16),C(15,16)})assert(!h(x,y));
    vector<List> inputs{{a},{b},{u},{v},B};
    for(int x:group(185,15,17))inputs.push_back(List{x});
    for(const auto& xs:inputs) {
        for(int y:group(185,16,16)) {
            if((xs==List{a}||xs==List{b})&&(y==L(16,2)||y==L(16,8)))continue;
            if(xs==List{u} && y==L(16,8))continue;
            assert(row(xs,y).empty());
        }
        assert(row(xs,L(16,8))==row(xs,L(18,1)));
        assert(row(xs,L(17,2)).empty() && row(xs,L(17,8)).empty());
        if(xs!=B&&xs!=List{a}&&xs!=List{b})assert(row(xs,L(17,1)).empty());
    }
    assert(row({u},L(16,8))==unit);
    fixed({v},E,{L(17,32)});
    cout<<"PASS complementary test and Moore choices through 17 for X13[38]"<<endl;
    assert(row({b},L(16,8))==unit);
    for(int x:group(185,17,17)){
        assert(row({x},X(18,8))==(x==L(17,1)?unit:Poly{}));
        fixed({x},group(184,19,19),
              x==L(17,4)?List{J(19,2),J(19,16)}:
              x==L(17,16)?List{J(19,2),J(19,4),J(19,16)}:List{});
    }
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
    // Four-layer raw cycles and product columns from 19.
    for(int m:{1,2,4,8,16}){
        int r=m==2?25:m==4?8:m==8?20:0;
        List D;
        for(int i:{1,2,4,8,16})if(i&r)D.push_back(J(22,i));
        fixed({L(19,m)},group(184,21,22),D);
    }
    for(int m:{1,2,4,8})
        fixed({L(20,m)},group(184,22,22),m==1?List{J(22,1),J(22,2),J(22,4)}:List{});
    for(int x:{L(19,1),L(19,16)}) {
        fixed({x},group(200,20,20),{});
        fixed({x},group(192,20,20),{});
    }
    for(int x:group(184,20,20))
        for(int y:group(199,21,21))if(y!=Y(21,16))assert(row({x},y).empty());
    for(int n:{199,200})for(int x:group(n,19,20))assert(!h(x,Y(21,4)));
    for(int x:group(200,19,19))fixed({x},group(199,21,21),{});
    for(int x:group(200,20,20))fixed({x},group(200,21,21),{});
    // The extra lift through 21 in the full finite group.
    E=group(199,18,21);append(E,200,18,21);
    fixed({X(17,64)},E,{X(21,8)});
    cout<<"PASS final top test and temporary double on X17[64]"<<endl;
}
