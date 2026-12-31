// Include sigma_common.hpp before this file.
void erinput(const Computation& c) {
    using namespace sigma;
    const MatrixTest m{c};
    const int a=cell(200,13,2), b=cell(200,13,4), d=cell(200,13,32);
    const int u=cell(200,14,64), v=cell(200,15,128);
    const int e=cell(199,16,256), f=cell(199,18,64);
    List S{a,b,d};
    append(S,200,14,18);
    direct(S,{e,f});
    ac({a,b,d,u,v});
    for(int x:S){
        assert(!h(x,u) && !h(x,v));
        assert(h(x,e)==(x==u) && h(x,f)==(x==v));
    }
    assert(m.entry(u,e)==one && m.entry(v,f)==one);
    erase(S,u);erase(S,v);
    const int z=cell(201,14,64);
    List T;
    append(T,201,13,16);
    direct(S,T);
    for(int x:S)for(int y:T)
        assert(h(x,y)==((x==a || x==d) && y==z));
    assert(m.entry(a,z)==one && m.entry(d,z)==one);
    for(int y:P.group[201][17])
        if(y!=cell(201,17,1) && y!=cell(201,17,4))
            for(int x:S)assert(!h(x,y));
    const int t=cell(202,14,2), k=cell(201,17,4);
    List O;
    append(O,201,15,17);
    direct({t},O);
    for(int y:O){
        assert(h(t,y)==(y==k));
        assert(m.entry(t,y)==(y==k?one:zero));
    }
    cout<<"PASS boundary representative for Z17[4]"<<endl;
    cout<<"PASS X13[38], two forced zeros, eta through 16 and support at Z17"<<endl;
}
