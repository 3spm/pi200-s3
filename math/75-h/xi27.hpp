namespace xi27 {
void run(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto has=[](const List& a,int u){return find(a.begin(),a.end(),u)!=a.end();};
    int x=X(19,16),last=X(27,64),t=Y(32,2);
    for(int s:{18,19,20})m.column(Z(17,2),200,s,s==20?8:0);
    List all{x};append(all,200,20,31);
    // Two optional lift coefficients have been set to zero.
    List I;
    for(int i:all)if(i!=X(20,8)&&i!=X(21,16))I.push_back(i);
    auto only=[&](int y,List pred){
        direct(I,{y});
        for(int i:I)assert(m.entry(i,y)==(has(pred,i)?one:zero));
        for(int i:pred)assert(has(I,i));
    };
    only(Y(25,8),{X(22,2)});
    only(Y(24,4),{X(21,2),X(22,2)});
    only(Y(23,1),{X(20,2),X(21,2)});
    for(int i:{X(22,2),X(21,2),X(20,2)}){
        for(int z:I)assert(!h(z,i));
        I.erase(find(I.begin(),I.end(),i));
    }
    List pivots={x},F;
    auto read=[&](int y,List T){
        for(int i:I)if(!has(pivots,i)){
            Row a;
            for(int t:T)plus_in(a,m.entry(i,t));
            assert(a==(i==y?one:zero));
        }
        assert(has(I,y)&&!has(pivots,y));
        pivots.push_back(y);
        F.insert(F.end(),T.begin(),T.end());
    };
    read(X(20,1),{Y(25,2)});
    read(X(20,4),{Y(27,4)});
    read(X(21,32),{Y(26,16),Y(27,1)});
    read(X(21,4),{Y(24,16)});
    read(X(21,1),{Y(24,8)});
    read(X(22,1),{Y(25,1)});
    read(X(22,8),{Y(27,1),Y(28,16)});
    read(X(21,8),{Y(27,2)});
    read(X(23,8),{Y(26,32)});
    read(X(24,2),{Y(27,1)});
    direct(I,F);ac(pivots);
    for(int i:pivots)for(int z:I)assert(!h(z,i));
    // Moore obstruction, checked on every possible top input.
    List fixed={X(22,4),X(23,16),X(24,32),X(25,1),
                X(25,4),X(26,2),X(27,2),last};
    int d=X(23,2),e=X(24,4);
    List tests=fixed,via;
    tests.push_back(d);tests.push_back(e);
    append(via,201,19,26);
    List domain=I;
    domain.insert(domain.end(),via.begin(),via.end());
    direct(domain,tests);
    for(int i:I)for(int y:tests)if(h(i,y))assert(has(pivots,i));
    auto sum=[&](int i){
        Row a;
        for(int y:fixed)plus_in(a,m.entry(i,y));
        return a;
    };
    Row l=sum(Z(20,1)),r=sum(Z(20,2));
    for(int i:via){
        Row a=sum(i);
        auto apply=[&](int u,const Row& coefficient){
            Row b=m.entry(i,u);
            assert(b==one||b==zero);
            if(b==one)plus_in(a,coefficient);
        };
        apply(d,l);apply(e,r);
        assert(a.empty());
    }
    Row atom=m.entry(x,last);
    assert(atom.size()==1 && atom!=one);
    Id k=atom[0];
    for(int i:pivots){
        for(int y:tests)if(y!=last||i!=x){
            Row a=m.entry(i,y);assert(a.empty()||a.back()<k);
        }
        for(int y:F){Row a=m.entry(i,y);assert(a.empty()||a.back()<k);}
    }
    assert((l.empty()||l.back()<k)&&(r.empty()||r.back()<k));
    cout<<"PASS Moore relation at X27[64]"<<endl;

    // Joint test with Y28[8] to remove all height-two corrections.
    int b=Y(28,8);
    Row v=m.entry(X(24,16),t);
    List out={t,b},middle;
    ac(out);
    for(int n:{199,200})for(int s:{30,31})
        for(int i:P.group[n][s])assert(!h(i,t));
    for(int i:I)for(int y:out){
        assert(h(i,y)<=2);
        if(h(i,y)==2)for(int j=0;j<int(P.cells.size());++j)
            if(h(i,j)&&h(j,y)&&!has(middle,j))middle.push_back(j);
    }
    ac(middle);
    auto killed=[&](int i){
        Row a=m.entry(i,b);
        assert(a==one||a==zero);
        assert(m.entry(i,t)==(a==one?v:zero));
    };
    for(int i:middle)killed(i);
    for(int i:I)if(!has(pivots,i))killed(i);
    for(int i:pivots)assert(!has(middle,i));
    cout<<"PASS two-layer elimination for xi on X19[16]"<<endl;
}
}
