void check(const Computation& c) {
    auto cell=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto T=[&](int s,Id b){return cell(198,s,b);};
    auto Y=[&](int s,Id b){return cell(199,s,b);};
    auto X=[&](int s,Id b){return cell(200,s,b);};
    auto Z=[&](int s,Id b){return cell(201,s,b);};
    using List=vector<int>;
    auto cells=[&](int n,int start,int end){
        List v;
        for(int t=start;t<=end;t++)for(int x:P.group[n][t])v.push_back(x);
        return v;
    };
    auto present=[](const List& v,int z){return find(v.begin(),v.end(),z)!=v.end();};
    auto ac=[](const List& a){
        for(int x:a)for(int y:a)assert(!order.height[x][y]);
    };
    auto direct=[&](const List& from,const List& to,const List& relevant){
        List inputs,outputs;
        for(int x:from)for(int y:to)if(P.gap(x,y)>0) {
            assert(P.gap(x,y)<=max_gap && order.height[x][y]<=1);
            if(order.height[x][y]){
                assert(present(relevant,x));inputs.push_back(x);outputs.push_back(y);
            }
        }
        ac(inputs);ac(outputs);
        for(int x:from)for(int y:inputs)assert(!order.height[x][y]);
    };
    auto entry=[&](const List& src,int y){
        Row r;
        for(int x:src)if(P.gap(x,y)>0){
            int d=P.degree(x,y);
            assert(0<=d && d<=2 && order.height[x][y]<=1);
            if(order.height[x][y])for(auto& [op,a]:c.operation(x,y)){
                assert(op==alg.base[d]);plus_in(r,c.equations.reduce(a));
            }
        }
        return r;
    };
    const Row zero{},one{0};
    auto flip=[&](Row r){plus_in(r,one);return r;};
    const List t{T(25,1),T(25,2),T(25,16),T(26,16),T(26,2),T(26,4),T(27,2)};
    List src=cells(199,21,26);
    List initial{Y(21,1),Y(21,2),Y(21,4),Y(21,8),Y(21,16),
                 Y(22,1),Y(22,2),Y(22,4),Y(24,1),Y(24,2)};
    assert(cells(199,21,21).size()==5 && cells(199,22,22).size()==5);
    direct(src,t,initial);
    const vector<List> inputs{{Y(21,2),Y(22,2),Y(22,4)}, {Y(21,1),Y(22,1)},
        {Y(22,1),Y(22,4)}, {Y(22,4)}, {Y(21,2),Y(21,4),Y(21,8),Y(21,16)}};
    for(int i=0;i<5;i++)for(int x:initial)
        assert(entry({x},t[i])==(present(inputs[i],x)?one:zero));
    const List A{Z(20,1),Z(20,2),Z(20,4),Z(21,1)};
    const vector<List> groups{
        {Y(21,2),Y(21,4),Y(22,2),Y(24,1)}, {Y(21,4),Y(21,8),Y(24,2)},
        {Y(21,4),Y(21,16),Y(24,2)}, {Y(22,16)}, {Y(22,8)},
        A, {Z(20,8)}, {Z(20,16)}, {Z(22,1)}};
    for(int i:{5,6}) {
        for(int j=0;j<5;j++)assert(entry(groups[j],t[i])==zero);
        for(int x:{Y(24,1),Y(24,2)})assert(entry({x},t[i])==((x==Y(24,i==5?2:1))?one:zero));
    }
    cout<<"PASS early projections of a lift through 27 from Y21"<<endl;
    for(int x:{Y(21,1),Y(22,1),Y(22,4)})src.erase(find(src.begin(),src.end(),x));
    {
        // All possible inputs for the Moore extension starting at 20.
        List from=src;
        for(int x:cells(199,27,27))from.push_back(x);
        for(int x:cells(200,20,27))from.push_back(x);
        List tests{Y(25,8),Y(24,4),Y(23,1),Y(25,2),Y(27,4),Y(24,8),Y(25,1),
                   Y(24,16),Y(26,16),Y(27,1),Y(28,2)};
        direct(from,tests,from);
        List free{Y(22,8),Y(22,16),X(20,8),X(21,8),X(21,16)};
        for(int x:cells(200,22,27))if(x!=X(22,1)&&x!=X(22,2))free.push_back(x);
        for(int x:cells(199,23,27))if(x!=Y(24,1)&&x!=Y(24,2))free.push_back(x);
        List piv{X(22,2),X(21,2),X(20,2),X(20,1),X(20,4),X(21,1),X(22,1),
                 X(21,32),X(21,4)};
        assert(from.size()==free.size()+piv.size()+7);
        // Triangular pivots. Add the two rows at 26 and 27 in the last step.
        auto test=[&](const List& v,int i){
            Row r=entry(v,tests[i]);
            if(i==8)plus_in(r,entry(v,tests[9]));
            return r;
        };
        for(int i=0;i<9;i++){
            assert(test(i==8?List{X(21,4),X(21,32),X(21,1),X(22,1)}:List{piv[i]},i)==one);
            for(int x:free)assert(test({x},i).empty());
            for(int j=i+1;j<9;j++){
                Row r=test({piv[j]},i);
                assert(r==((i>=5 && j==8)?one:zero));
            }
        }
        List a=groups[0], b=groups[1], z=groups[2];
        a.insert(a.end(),{X(21,4),X(21,32),X(22,1)});
        b.insert(b.end(),{X(20,4),X(21,32),X(22,1)});
        z.push_back(X(21,32));
        for(int i=0;i<9;i++)for(auto col:{a,b,z})assert(test(col,i).empty());
        Row D=entry({X(21,1),X(21,4),X(22,1)},tests[10]);
        for(int x:free)assert(entry({x},tests[10]).empty());
        assert(entry(a,tests[10])==D && entry(b,tests[10])==D && entry(z,tests[10]).empty());
        cout<<"PASS Moore top X20 bit 4 = b and X21 bit 4 = a, next test D(a+b)"<<endl;
        // Remove X20[8] by the pinch of an ordinary incoming lift at that unit.
        // Then discard the previously forced zero inputs.
        for(int x:{X(20,1),X(20,2),X(20,8),X(21,1),X(21,2),X(22,2)}){
            for(int u:from)assert(!order.height[u][x]);
            from.erase(find(from.begin(),from.end(),x));
        }
        for(int n:{199,200})for(int x:cells(n,28,29)){
            from.push_back(x);free.push_back(x);
        }
        List next{Y(27,2),Y(29,4),Y(30,1)};
        direct(from,next,from);
        auto last=[&](const List& v){
            Row r=entry(v,next[1]);plus_in(r,entry(v,next[2]));return r;
        };
        a.push_back(Y(22,16));z.push_back(Y(22,16));
        Row alpha=entry({X(23,4)},next[2]),Q=last({X(21,8)});
        for(int x:free)if(x!=X(20,8) && x!=Y(22,16)){
            bool one_at_27=x==Y(22,8) || x==X(21,8);
            bool alpha_at_end=x==X(22,8) || x==X(23,4);
            assert(entry({x},next[0])==(one_at_27?one:zero));
            assert(last({x})==(one_at_27?Q:alpha_at_end?alpha:zero));
        }
        assert(entry(a,next[0]).empty() && entry(z,next[0]).empty() && last(z).empty());
        cout<<"PASS two later Moore rows with only the alpha ambiguity"<<endl;
    }
    List all;
    for(const List& g:groups)for(int x:g)all.push_back(x);
    const List top{Z(20,1),Z(20,2),Z(20,4),Z(20,8),Z(20,16),Z(21,1),Z(22,1)};
    for(int z:top)for(int x:src)assert(!order.height[x][z]);
    src.insert(src.end(),top.begin(),top.end());
    ac(all);
    List out=cells(200,21,25);
    out.push_back(X(26,2));out.push_back(X(27,2));
    direct(src,out,all);
    for(int x:cells(200,26,26))assert(!order.height[x][X(27,2)]);
    const Row p=entry({Z(20,2)},X(24,32)),v=entry({Z(20,16)},X(24,32));
    for(int y:out){
        vector<Row> row(9);
        if(y==X(23,16))row={zero,zero,zero,one,zero,zero,one,one,zero};
        if(y==X(24,1)||y==X(24,8)||y==X(24,16)||y==X(25,2))
            row={zero,one,one,zero,zero,flip(p),zero,one,one};
        if(y==X(24,32))row={one,one,zero,zero,one,p,zero,v,one};
        if(y==X(25,4))row={zero,one,one,zero,zero,zero,one,zero,zero};
        if(y==X(26,2))row={zero,one,zero,zero,zero,zero,zero,one,zero};
        if(y==X(27,2))row={one,one,one,zero,zero,flip(p),zero,one,one};
        for(int i=0;i<9;i++)assert(entry(groups[i],y)==row[i]);
    }
    cout<<"PASS corrected eta test on Y21 gives X26 bit 2 = d+c and X27 bit 2 = a"<<endl;
    List raw{X(26,2),X(26,4),X(26,8),X(27,2),X(27,16)};
    direct(cells(200,26,30),{Y(29,8),Y(31,32)},raw);
    for(int x:raw) {
        assert(entry({x},Y(29,8))==((x==X(26,2)||x==X(27,2))?zero:one));
        assert(entry({x},Y(31,32))==one);
    }
    cout<<"PASS any such lift through 31 has d=a+c"<<endl;
}
