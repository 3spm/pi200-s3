    V i{T(14,4),T(16,2),T(16,256),T(16,16),T(17,2),T(15,4),T(16,1024)};
    V o=plus(rg(197,15,19),ld(197,20,7));o.push_back(Q(22,1));
    V p{Q(18,4),Q(18,16),Q(19,2),Q(19,4)};
    test(i,o,true);
    for(int k=0;k<(int)p.size();k++){
        assert(val(i[k+1],p[k])==one);
        for(int j=k+2;j<=4;j++)assert(val(i[j],p[k])==z);
    }
    for(int x:i){
        assert(val(x,Q(18,4))==val(x,Q(18,8)));
        assert(val(x,Q(18,16))==val(x,Q(20,2)));
        assert(val(x,Q(18,16))==val(x,Q(20,4)));
        assert(sum({x},{Q(18,4),Q(19,2),Q(19,4),Q(22,1)})==z);
        for(int y:o)if(h(x,y)&&find(p.begin(),p.end(),y)==p.end()&&y!=Q(18,8)&&y!=Q(20,2)&&y!=Q(20,4)&&y!=Q(22,1))assert(val(x,y)==z);
    }
    V j{T(15,4),T(17,2)};
    auto o2=rg(197,16,20);
    test(j,o2,true);
    for(int x:j){
        for(int y:o2)if(y!=Q(19,4)&&y!=Q(20,8))assert(val(x,y)==z);
        assert(sum({x},{Q(19,4),Q(20,8)})==(x==j[0]?one:z));
    }
    for(auto [x,t,y]:vector<array<int,3>>{{T(16,1024),21,Q(21,1)},{T(19,2),22,Q(22,2)}}){
        auto v=rg(197,P.cells[x].s+1,t);
        test({x},v,true);
        for(int b:v)assert(val(x,b)==(b==y?one:z));
    }
    cout<<"Examined T14[4] through 22"<<endl;
#pragma pop_macro("assert")
    if(failures)throw runtime_error("Unresolved signed tests in provisional argument");
}
