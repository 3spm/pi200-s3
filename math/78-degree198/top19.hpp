void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto Y=[](int s,int b){return cell(199,s,b);};
    auto X=[](int s,int b){return cell(200,s,b);};
    auto Z=[](int s,int b){return cell(201,s,b);};
    auto W=[](int s,int b){return cell(202,s,b);};
    List I;append(I,199,19,22);append(I,201,18,22);
    List A=I;A.push_back(X(19,16));
    append(A,200,20,21);append(A,202,18,21);
    auto joint=[](const List&I,const List&O){
        direct(I,O);
        for(int x:I)for(int y:O)if(h(x,y)){
            for(int z:I)assert(!h(z,x));
            for(int z:O)assert(!h(z,x));
        }
    };
    auto coeff=[&](int x,int y){
        Row r=m.entry(x,y);
        if(P.cells[x].n==199 && P.cells[y].n==201)plus_in(r,m.entry(x,y,1));
        return r;
    };
    auto row=[&](const List&I,int y,List q){
        for(int x:I)assert(coeff(x,y)==(find(q.begin(),q.end(),x)==q.end()?zero:one));
    };
    int top=Z(22,8),low=X(23,2);
    joint(I,{top,low}); joint(A,{top});
    for(int x:I)assert(coeff(x,top)==coeff(x,low));
    for(int x:A)if(x!=Z(18,1))
        row({x},top,{Y(21,1),Z(20,1),Z(20,4),X(20,2)});
    cout<<"PASS joint tests"<<endl;
    List early;append(early,201,18,20);
    joint(A,early);
    for(int j:early)row(A,j,j==Z(20,32)?List{Y(19,1),X(19,16)}:List{});
    for(int j:P.group[201][21])if(j!=Z(21,2))for(int x:A)assert(!h(x,j));
    for(int x:A)assert(!h(x,Z(22,1)));
    for(int i:{Z(20,32),Z(21,2)})assert(!h(i,top));
    for(int x:A)if(P.cells[x].n==202)assert(!h(x,top));
    cout<<"PASS early projections"<<endl;
    List wt{W(19,2),W(19,16),W(20,1)}, all;
    append(all,201,18,22);joint(wt,all);
    for(int j:all){
        if(j==Z(22,2))continue;
        row(wt,j,j==Z(22,4)?List{W(19,2)}:j==Z(22,16)?List{W(19,16)}:List{});
    }
    assert(coeff(W(20,1),Z(22,2))==one);
    m.column(Z(20,16),200,22,0);
    m.column(Z(20,16),201,21,2);
    assert(!h(Z(20,16),top));
    cout<<"PASS removals"<<endl;
    List xi{X(19,16)};append(xi,200,20,24);
    List tests{Y(23,1),Y(24,4),Y(25,8)};
    joint(xi,tests);
    for(int i:xi){
        Row r;
        for(int j:tests)plus_in(r,coeff(i,j));
        assert(r==(i==X(20,2)?one:zero));
    }
    cout<<"PASS the common product projection from 19 through 22"<<endl;
}
