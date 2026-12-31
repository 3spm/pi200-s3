// Stable arrival at S(199,31) and the nu comparison on the two eta sources.
namespace nuarrival {
using Cells=vector<int>;
void run(const Computation& c) {
    auto id=[](int n,int s,Id b){
        assert(has_single_bit(b));
        return P.index(n,s,countr_zero(b));
    };
    auto B=[&](int s,Id b){return id(194,s,b);};
    auto T=[&](int s,Id b){return id(195,s,b);};
    auto U=[&](int s,Id b){return id(196,s,b);};
    auto V=[&](int s,Id b){return id(197,s,b);};
    auto D=[&](int s,Id b){return id(198,s,b);};
    auto Y=[&](int s,Id b){return id(199,s,b);};
    auto X=[&](int s,Id b){return id(200,s,b);};
    auto Z=[&](int s,Id b){return id(201,s,b);};
    auto h=[](int x,int y){return order.height[x][y];};
    auto q=[&](int x,int y,int j=0,int cap=1){
        assert(h(x,y)<=cap);
        if(!h(x,y)||P.degree(x,y)<0)return Row{};
        auto op=alg.base[P.degree(x,y)]+j;
        for(auto& [k,r]:c.operation(x,y))if(k==op)return c.equations.reduce(r);
        return Row{};
    };
    const Row one{0};
    auto join=[](Cells x,const Cells& y){x.insert(x.end(),y.begin(),y.end());return x;};
    auto block=[](int n,int a,int b){
        Cells x;
        for(int s=a;s<=b;++s)for(int i:P.group[n][s])x.push_back(i);
        return x;
    };
    auto omit=[](Cells x,const Cells& y){
        Cells r;
        for(int i:x)if(find(y.begin(),y.end(),i)==y.end())r.push_back(i);
        return r;
    };
    auto pred=[&](const Cells& x,const Cells& y){
        Cells r;
        for(int i:x)for(int j:y)if(h(i,j)){r.push_back(i);break;}
        return r;
    };
    auto succ=[&](const Cells& x,const Cells& y){
        Cells r;
        for(int j:y)for(int i:x)if(h(i,j)){r.push_back(j);break;}
        return r;
    };
    auto antichain=[&](const Cells& x){assert(pred(x,x).empty());};
    auto same=[](Cells x,Cells y){
        sort(x.begin(),x.end());sort(y.begin(),y.end());assert(x==y);
    };
    auto direct=[&](const Cells& x,const Cells& y){
        antichain(x);antichain(y);assert(pred(y,x).empty());
        for(int i:x)for(int j:y)assert(h(i,j)<=1);
    };
    auto row=[&](Cells x,int y,Cells ones){
        auto a=pred(x,{y});direct(a,{y});
        Cells r;
        for(int i:a){
            auto p=q(i,y);
            if(p.empty())continue;
            assert(p==one);r.push_back(i);
        }
        same(r,ones);
    };
    auto column=[&](int x,Cells y,Cells ones){
        auto b=succ({x},y);direct({x},b);
        Cells r;
        for(int j:b){
            auto p=q(x,j);
            if(p.empty())continue;
            assert(p==one);r.push_back(j);
        }
        same(r,ones);
    };
    // Chart 7899 -> 8114 forces p=1.
    auto p=q(id(166,21,2),id(165,24,1));
    assert(p.size()==1);
    for(int i:block(166,21,22))for(int j:block(165,23,24)){
        if(i==id(166,21,2)&&j==id(165,24,1))continue;
        assert(q(i,j).empty());
    }
    // Initial exclusions.
    Cells all=block(200,21,30);
    row(all,Y(24,4),{X(22,4)});
    row(all,Y(26,2),{X(21,2)});
    all=omit(all,{X(22,4),X(21,2)});
    row(all,Y(26,4),{X(24,4)});
    all=omit(all,{X(24,4)});
    row(all,Y(28,2),{X(26,1)});
    all=omit(all,{X(26,1)});
    auto z=Z(20,2);
    same(succ({z},block(200,21,24)),{X(23,1),X(23,2)});
    assert(q(z,X(23,1))==one);
    assert(pred(block(200,21,23),{X(24,1)}).empty());
    assert(pred(block(201,20,23),{X(24,1)}).empty());
    cout<<"PASS initial exclusions and removal at X23"<<endl;
    // Triangular correction table.
    Cells a={Y(25,4),Y(26,1),Y(29,2),Y(27,4),Y(27,1),Y(29,1)};
    Cells b={X(23,4),X(23,2),X(25,1),X(24,2),X(25,2),X(25,4)};
    Cells initial={X(21,1),X(22,1),X(22,2),X(22,8),X(23,1),X(24,1)};
    Cells i=join(initial,b);
    Cells o=join(a,{Y(28,2),Y(28,16),Y(29,4),Y(29,16)});
    same(succ(i,omit(block(199,21,29),{Y(29,8),Y(29,32)})),o);
    direct(i,o);
    for(int k=0;k<a.size();++k){
        assert(q(b[k],a[k])==one);
        for(int l=k+1;l<a.size();++l)assert(q(b[l],a[k]).empty());
    }
    for(int x:i){
        assert(q(x,Y(28,2)).empty()&&q(x,Y(29,16)).empty());
        assert(q(x,Y(28,16))==q(x,Y(25,4)));
        assert(q(x,Y(29,4))==q(x,Y(29,2)));
    }
    // Raw cycles at 29 and 30.
    row(block(199,29,29),D(31,4),{Y(29,8),Y(29,32)});
    row(block(199,30,30),D(32,8),{Y(30,1)});
    row(block(199,30,30),D(32,128),{Y(30,2),Y(30,8)});
    column(X(27,1),block(199,29,29),{Y(29,8),Y(29,32)});
    column(X(28,16),block(199,30,30),{Y(30,2),Y(30,8)});
    column(X(28,1),block(199,30,30),{Y(30,4)});
    cout<<"PASS every choice of early symbols reaches 30"<<endl;
    // Height-two scalar fold on the remaining tests.
    int y=Y(30,4),t=Y(31,2);
    Cells m={X(26,2),X(27,1),X(27,2),Y(29,16)};
    Cells j=join(i,{X(28,1)});
    Cells k=join(a,{y,t});
    same(pred(all,k),join(j,omit(m,{Y(29,16)})));
    antichain(j);antichain(m);antichain(k);
    assert(pred(k,join(j,m)).empty()&&pred(m,j).empty());
    for(int x:j)for(int w:k){
        if(w!=y){assert(h(x,w)<=1);continue;}
        assert(h(x,w)<=2);
        for(int u=0;u<(int)P.cells.size();++u)if(h(x,u)&&h(u,w))
            assert(find(m.begin(),m.end(),u)!=m.end());
        assert(q(x,Y(29,16)).empty());
    }
    for(int u:m)for(int w:k){
        if(u!=Y(29,16))assert(q(u,w).empty());
        else if(w!=y)assert(!h(u,w));
    }
    assert(q(X(28,1),y)==one&&q(X(28,1),t)==p);
    assert(q(X(28,16),t).empty());
    // Full quotient at 31.
    row(block(199,31,31),D(33,1),{Y(31,1)});
    row(block(199,31,31),D(33,8),{Y(31,8)});
    row(block(199,31,31),D(33,32),{Y(31,64),Y(31,128)});
    Cells r=omit(block(199,31,34),{Y(31,1),Y(31,8)});
    row(r,D(34,16),{Y(31,32)});
    row(omit(r,{Y(31,32)}),D(35,16),{Y(31,2),Y(31,16)});
    column(X(29,1),block(199,31,31),{Y(31,4)});
    column(X(29,4),block(199,31,31),{Y(31,64),Y(31,128)});
    cout<<"PASS quotient at Y31 generated by masks 4,192 and the test on 18"<<endl;
    // Ceta, the coextension of nu, and the bottom scalar at 30.
    Cells l={T(20,1),T(21,1),T(21,2),T(22,2),T(23,2),T(23,8),T(24,1),T(25,1)};
    Cells v={V(22,2),V(24,1),V(24,4),V(24,16),V(25,32),V(25,1),V(26,2)};
    Cells low=join(block(200,21,22),{X(24,1)});
    direct(pred(l,{B(30,4)}),{B(30,4)});
    assert(pred(v,low).empty());
    assert(pred(join(block(200,21,23),block(201,20,23)),low).empty());
    antichain(low);
    assert(pred(low,l).empty());
    for(int x:l)for(int w:low){
        if(x==T(20,1)&&w==X(22,8))continue;
        assert(q(x,w,2)==(x==T(21,1)&&w==X(22,2)?one:Row{}));
    }
    int from=T(20,1),to=X(22,8),m1=D(21,16),m2=Y(21,2);
    assert(h(from,to)==2&&q(from,to,2,2)==one);
    Cells middles;
    for(int x=0;x<(int)P.cells.size();++x)
        if(h(from,x)&&h(x,to))middles.push_back(x);
    same(middles,{m1,m2});
    assert(q(from,m1).empty()&&q(from,m1,1)==one);
    assert(q(from,m2).empty()&&q(from,m2,1)==one);
    assert(q(m1,to)==one&&q(m1,to,1)==one&&q(m2,to)==one);
    // The suspended connecting class on the two-cell complex.
    Cells u=join({U(28,16)},join(block(196,29,30),block(194,30,30)));
    row(u,T(31,4),{U(28,16),U(29,8)});
    Cells top=block(200,28,30);
    Cells target=join(block(199,29,30),{Y(31,2)});
    Cells inputs=pred(join(u,top),target);
    direct(inputs,succ(inputs,target));
    same(inputs,{U(29,1),U(29,8),B(30,4),X(28,1),X(28,16)});
    same(succ(inputs,target),{Y(30,2),Y(30,4),Y(30,8),Y(31,2)});
    for(int w:target)for(int x:inputs){
        Row expected;
        if(w==Y(30,4)&&(x==U(29,1)||x==U(29,8)||x==X(28,1)))expected=one;
        if((w==Y(30,2)||w==Y(30,8))&&x==X(28,16))expected=one;
        if(w==Y(31,2)&&(x==U(29,1)||x==B(30,4)))expected=one;
        if(w==Y(31,2)&&x==X(28,1))expected=p;
        assert(q(x,w,x==B(30,4)?2:0)==expected);
    }
    cout<<"PASS coextension symbols, and terminal formula e+[4]B30"<<endl;
    // Subtracting the two representatives.
    assert(pred(block(195,20,20),{T(21,1)}).empty());
    assert(pred(join(block(195,18,22),block(196,17,22)),{T(23,1)}).empty());
    Cells residual=block(195,21,27);
    row(residual,B(23,2),{T(21,8)});
    residual=omit(residual,{T(21,8),T(21,16),T(21,1)});
    row(residual,B(24,8),{T(22,4)});
    residual=omit(residual,{T(22,4)});
    row(residual,B(25,32),{T(23,16)});
    residual=omit(residual,{T(23,16)});
    row(residual,B(27,16),{T(23,1),T(23,4),T(24,4)});
    row(residual,B(28,8),{T(21,2),T(21,4),T(23,4),T(24,4)});
    Cells both={B(27,16),B(28,8)};
    direct(pred(residual,both),both);
    cout<<"PASS t21.2+t21.4=t23.1 after subtraction"<<endl;
}
}
