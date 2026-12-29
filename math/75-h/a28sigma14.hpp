// Raw cycles in U(191,22..26) and five early lifts in U(185,12..13).
void check(const Computation& c) {
    using V=vector<int>;
    const Row one{0},zero{};
    auto m=[](int x){return 1u<<P.cells[x].i;};
    auto at=[](int n,int s,Id b){return P.index(n,s,countr_zero(b));};
    auto U=[&](int s,Id b){return at(192,s,b);};
    auto A=[&](int s,Id b){return at(191,s,b);};
    auto D=[&](int s,Id b){return at(190,s,b);};
    auto range=[&](int n,int a,int b){
        V r;
        for(int s=a;s<=b;++s)for(int x:P.group[n][s])r.push_back(x);
        return r;
    };
    auto h=[](int x,int y){return order.height[x][y];};
    auto ac=[&](const V& v){for(int x:v)for(int y:v)assert(!h(x,y));};
    auto direct=[&](const V& v,const V& w){
        V q,r;
        for(int x:v)for(int y:w)if(h(x,y)){
            assert(h(x,y)==1);
            q.push_back(x);r.push_back(y);
        }
        ac(q);ac(r);
        for(int y:r)for(int x:q)assert(!h(y,x));
    };
    auto val=[&](int x,int y){
        Row r;
        if(h(x,y)){
            assert(h(x,y)==1);
            int d=P.degree(x,y);
            assert(d==0 || d==8);
            for(auto &[k,a]:c.operation(x,y))
                if(k==alg.base[d])plus_in(r,c.equations.reduce(a));
        }
        return r;
    };
    auto lift=[&](int x,int t,Id mask){
        auto p=P.cells[x];
        V outs=range(p.n-1,p.s+1,t);
        direct({x},outs);
        assert(mask>>P.group[p.n-1][t].size()==0);
        for(int y:outs)assert(val(x,y)==((P.cells[y].s==t && (mask&m(y)))?one:zero));
    };
    if(first_grade==9){
        auto B=[&](int s,Id b){return at(185,s,b);};
        auto N=[&](int s,Id b){return at(184,s,b);};
        for(int x:{B(12,2),B(12,4),B(12,8),B(13,1),B(13,2)}){
            V O=range(184,P.cells[x].s+1,18);
            erase(O,N(18,32));
            direct({x},O);
            for(int y:O)assert(val(x,y)==zero);
            for(int y:P.group[192][P.cells[x].s+1])
                assert(val(x,y)==(m(y)==m(x)?one:zero));
        }
        lift(B(16,1),18,32);
        lift(B(17,4),19,18);
        assert(P.group[184][19].size()==5);
        for(int x:P.group[184][19])
            assert(val(x,at(183,21,16))==(m(x)==1?one:zero));
        cout<<"PASS initial lifts through 18 and corrections at 19"<<endl;
        V I=range(184,19,20);
        erase(I,N(19,1));erase(I,N(19,2));
        V O=range(191,20,20);
        O.push_back(A(21,1));
        direct(I,O);
        for(int x:I)for(int y:O)assert(val(x,y)==zero);
        assert(P.group[191][21].size()==3);
        lift(U(18,2),21,4);
        lift(U(19,1),21,6);
        cout<<"PASS first sigma product through 21"<<endl;
        return;
    }
    assert(first_grade==20);
    V r=range(191,22,29);
    erase(r,A(22,1));erase(r,A(22,2));
    V tests{D(26,1),D(26,2),D(27,16),D(27,32),D(28,4),D(29,8),D(29,16),D(30,2)};
    direct(r,tests);
    auto equation=[&](int y,const V& src,const V& omitted){
        for(int x:r)if(find(omitted.begin(),omitted.end(),x)==omitted.end())
            assert(val(x,y)==(find(src.begin(),src.end(),x)==src.end()?zero:one));
    };
    int a=A(22,4),b=A(22,8),i=A(23,1),j=A(23,2),k=A(23,4),u=A(25,2),v=A(26,1),w=A(27,1);
    equation(D(26,1),{i},{});
    equation(D(26,2),{b,i,j},{});
    equation(D(27,16),{k},{});
    equation(D(27,32),{u},{});
    equation(D(28,4),{},{i,b,j});
    Row p=val(b,D(28,4));plus_in(p,val(j,D(28,4)));
    assert(p==one);
    equation(D(29,16),{v},{b,j});
    equation(D(29,8),{a,v,w},{j,k});
    equation(D(30,2),{w},{b,i,j,k,u});
    assert(P.group[191][22].size()==4 && P.group[191][23].size()==4);
    assert(P.group[191][24].empty() && P.group[191][25].size()==4);
    assert(P.group[191][26].size()==2);
    lift(U(21,2),23,8);
    lift(U(23,1),25,9);
    lift(U(22,1),25,4);
    lift(U(21,8),25,8);
    cout<<"PASS all obstructions in grades 22 through 25 removable, only unit 2 at 26"<<endl;
    V inputs{A(26,2)};
    for(int x:P.group[191][27])inputs.push_back(x);
    V outputs=range(198,27,28);
    direct(inputs,outputs);
    for(int x:inputs)for(int y:outputs)
        if(P.cells[y].s==27||(m(y)&12))assert(val(x,y)==zero);
    cout<<"PASS the final sigma product misses both coordinates at grade 28"<<endl;
}
