void rank38(const Computation& c) {
    using namespace sigma;
    using trans13::Poly;
    trans13::Expansion e(c);
    const Poly unit{Row{}};
    auto C=[](int s,Id b=1){return cell(186,s,b);};
    auto X=[](int s,Id b=1){return cell(200,s,b);};
    auto Y=[](int s,Id b=1){return cell(199,s,b);};
    const MatrixTest m{c};
    const Poly u=unit,z;
    auto B=[](int s,Id b=1){return cell(185,s,b);};
    auto D=[](int s,Id b=1){return cell(187,s,b);};
    auto G=[](int s,Id b=1){return cell(194,s,b);};
    auto Q=[](int s,Id b=1){return cell(197,s,b);};
    auto T=[](int s,Id b=1){return cell(198,s,b);};
    auto Z=[](int s,Id b=1){return cell(201,s,b);};
    auto W=[](int s,Id b=1){return cell(202,s,b);};
    auto N=[](int s,Id b=1){return cell(204,s,b);};
    auto group=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    auto join=[](List a,const List& b){a.insert(a.end(),b.begin(),b.end());return a;};
    auto contains=[](const List& a,int x){return count(a.begin(),a.end(),x)>0;};
    auto add=trans13::sum;
    auto mul=trans13::product;
    auto value=[&](const List& xs,const List& ys){
        direct(xs,ys);
        Row q;
        for(int x:xs)for(int y:ys)if(h(x,y)){
            int d=P.degree(x,y),g=P.gap(x,y);
            assert(g>0 && g<=max_gap && d>=0 && d<=c.stored_width(g));
            for(const auto& [a,r]:c.operation(x,y))
                if(a==alg.base[d])plus_in(q,r);
        }
        return e.substitute(e.row(q,false));
    };
    auto test=[&](const List& xs,const List& ys,const List& support){
        direct(xs,ys);
        for(int i:support)assert(contains(xs,i));
        for(int i:xs)assert(value({i},ys)==(contains(support,i)?u:z));
    };
    auto support=[&](const List& xs,const List& ys,const List& allowed){
        direct(xs,ys);
        for(int i:xs)for(int j:ys)if(!contains(allowed,j))assert(value({i},{j})==z);
    };
    // Short Moore extension for gamma. The adjusted bottom is used for d.
    const int b=B(12,2),b8=B(12,8);
    const List r{b,b8};
    const Poly a=value({b},{C(15,16)});
    {
        List j=join(group(184,13,16),group(186,13,16));
        direct(r,j);
        for(int y:j)if(y!=C(16)&&y!=C(16,4)&&y!=C(16,8))
            assert(value({b},{y})==mul(a,value({b8},{y})));
        const List l{C(12,8),C(13),C(13,4)};
        const int top=C(14,2);
        List i=join(join(r,l),{top}),o=group(185,12,16);
        ac(i);direct(i,o);
        support({b,b8,top},o,{B(16,2),B(16,8)});
        for(int y:o)if(y!=B(16,2)&&y!=B(16,8))assert(value(l,{y})==z);
        assert(value(l,{B(16,2)})==u);
        assert(value({top},{B(16,2)})==z&&value({top},{B(16,8)})==u);
        for(int x:i)for(int y:group(186,13,15))if(h(x,y))for(int q:o)assert(!h(y,q));
        m.column(b,200,13,38);m.column(b8,200,13,4);
        test({C(16),C(16,4),C(16,8)},{Z(17)},{});
        support(group(187,13,14),group(194,14,15),{G(15,4)});
        support(join({G(15,4)},group(194,16,16)),group(201,15,17),{Z(17,4)});
        cout<<"PASS short Moore extension and sigma-square through 17"<<endl;
    }
    {
        const List i=join(join({X(13,2),X(13,4),X(13,32)},group(200,14,16)),group(202,12,16));
        const List j{Y(16,256),Y(17,2),Z(15,8),Z(17)};
        direct(i,join(j,{Z(14,64),Z(16,2)}));
        test(i,{Z(14,64)},{X(13,2),X(13,32),W(12,4)});
        test(i,{Z(16,2)},{W(12,2)});
        const Poly gamma=value({X(13,32)},{Z(17)});
        for(int x:i)if(x!=W(12,4)&&x!=W(12,2))
            assert(value({x},j)==(x==X(13,32)?gamma:z));
        cout<<"PASS common cone detects gamma, with all auxiliaries from 12"<<endl;
    }
    {
        const List s{b8,B(13,2),B(14),B(14,8),B(14,16)};
        const List i=join(join({b},s),group(185,15,15));
        const List j=group(186,12,16);
        direct(i,j);
        support(group(185,15,15),j,{});
        support({Z(14,2),Z(14,4)},group(200,15,18),{X(18,8)});
        const Poly d0=value({Z(14,2)},{X(18,8)}),d1=value({Z(14,4)},{X(18,8)});
        for(int y:j){
            Poly v=add(value({b},{y}),mul(a,value({b8},{y})));
            if(y!=C(16,8))assert(v==(y==C(16)||y==C(16,4)?d0:z));
            assert(value(s,{y})==(y==C(16,8)?add(u,d1):z));
        }
        for(int x:join(i,{C(13,4),C(12,8),C(13),C(14,2),C(15,4)}))
            assert(!h(x,D(14)));
        support({B(17)},group(186,18,18),{});
        support(group(186,17,17),{Z(18,128)},{});
        cout<<"PASS adjusted bottom eta and obstruction on the simultaneous cone"<<endl;
    }
    {
        List i=group(187,13,16);erase(i,D(14));
        const List j{G(16,2),G(16,4),G(17)};
        direct(i,join(j,group(194,13,15)));
        support(i,group(194,13,15),{G(15,4)});
        test(i,j,{});
        const List g=join({G(15,4)},group(194,16,17));
        for(int x:g)for(int y:j)assert(!h(x,y));
        const List out=join(group(201,13,17),{Z(18,128)});
        support(g,out,{Z(17,4),Z(18,128)});
        test(g,{Z(18,128)},j);
        support({W(14,2)},out,{Z(17,4)});
        test({W(14,2)},{Z(17,4)},{W(14,2)});
        cout<<"PASS restricted sigma-square misses Z18[128]"<<endl;
    }
    {
        const List i=join({X(13,2),X(13,4),X(13,32)},group(200,14,19));
        const List w=group(202,12,17);
        const int a1=X(14,64),a2=X(14,2),a3=X(15,128),t=X(17,16);
        const int f=Y(17,8),g=Y(20,4);
        direct(join(i,w),{Y(16,256),Y(17,2),Y(18,64),f,g,Z(16,2),Z(18,128)});
        test(i,{Y(16,256)},{a1});test(i,{Y(17,2)},{a1,a2});test(i,{Y(18,64)},{a3});
        test(join(i,w),{Z(16,2)},{W(12,2)});
        test(join(i,w),{Z(18,128)},{W(12,2),t});
        const auto s=value({X(15,64)},{g});
        for(int x:i)if(x!=a1&&x!=a2&&x!=a3&&x!=X(13,2)&&x!=X(13,32))
            assert(add(value({x},{g}),mul(s,value({x},{f})))==(x==t?u:z));
        assert(value({X(13,2),X(13,32)},{f})==z);
        cout<<"PASS transfer from the two intrinsic tests to d"<<endl;
    }
    // Lift on mask 32. Read the intrinsic test in degree 198 first.
    {
        List i=group(198,12,19);
        test(i,{Q(16,64)},{T(13,2)});erase(i,T(13,2));
        test(i,{Q(17,128)},{T(14)});erase(i,T(14));
        const List ti{T(12),T(14,16)},to{Q(18,16),Q(20,2)};
        test(i,{Q(17,32)},ti);
        direct(i,to);
        for(int x:i)if(!contains(ti,x))assert(value({x},to)==z);
        const Poly q=value(ti,to);
        const List k{X(13,32),X(15,64)};
        for(int x:group(200,14,15))assert(!h(k[0],x));
        const List y=group(199,14,18),xx=group(200,13,18);
        direct(k,y);
        for(int j:y)assert(value(k,{j})==z);
        const List mk=join(k,{Z(14,8),Z(15)});
        for(int x:mk){
            for(int j:group(200,13,15))assert(!h(x,j));
            for(int j:group(201,13,15))if(h(x,j))assert(j==Z(14,64));
        }
        const List rest=join({Z(14,64)},join(group(200,16,17),group(201,16,17)));
        direct(join(mk,rest),xx);support(rest,xx,{});
        for(int j:xx)assert(value(mk,{j})==z);
        cout<<"PASS mask 32 early bottom and Moore corrections"<<endl;

        const List w{W(12,4),W(13,2)},w0{W(13),W(14,2),W(15),W(16,2)};
        const List x=group(200,16,21),d=join(w0,x),l=join(k,w),s=join(l,d);
        const List y2{Y(21,16),Y(22,16)},y3{Y(19,8),Y(21,4)};
        const List out=join(group(201,13,17),{Z(18),Z(18,2),Z(18,4),Z(18,8),Z(18,128)});
        direct(s,join(join(y2,y3),join({Z(19,8)},out)));
        assert(value(k,y2)==q);
        test(x,y2,{X(17,16)});
        assert(add(value(k,y3),value(l,{Z(19,8)}))==z);
        test(x,join(y3,{Z(19,8)}),{X(17,16)});
        test(w0,{Z(19,8)},{});
        for(int j:out){
            if(j==Z(17,4)||j==Z(18,4)||j==Z(18,8))continue;
            assert(value(l,{j})==z);
            test(d,{j},j==Z(18,128)?List{X(17,16)}:List{});
        }
        assert(value(l,{Z(18,4),Z(18,8)})==z);
        test(d,{Z(18,4),Z(18,8)},{});
        cout<<"PASS mask 32 eta product through 18 and first test at 19"<<endl;

        const int p=cell(205,14,4),p1=cell(205,17,1);
        direct(s,{p,p1});
        for(int j:{p,p1})for(int x:s)if(h(x,j)){
            assert(j==p?contains(w,x):x==W(12,4)||x==W(13));
            assert(value({x},{j})==(j==p?u:z));
        }
        assert(value(w,{p})==z);
        List v=group(205,18,21);
        for(int j:group(205,12,17))if(j!=p)
            for(int x:s)if(h(x,j)){v.push_back(j);break;}
        const List btm=join({Z(18,128)},group(201,19,23));
        const List j{N(18),N(22,2),N(22,16),X(23,16)};
        direct(join(btm,v),j);
        test(v,{N(18),N(22,2),N(22,16)},{p1});
        test(btm,j,{Z(19,8),Z(19,16)});
        cout<<"PASS mask 32 nu coextension equates both tests at 19"<<endl;
    }
}
