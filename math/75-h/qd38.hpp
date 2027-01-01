// Include ../66-hidden19/sigma_common.hpp first.  Use the compat placement.
void check(const Computation& c) {
    using namespace sigma;
    const MatrixTest M{c};
    auto X=[](int s,Id m){return cell(200,s,m);};
    auto Y=[](int s,Id m){return cell(199,s,m);};
    auto Z=[](int s,Id m){return cell(201,s,m);};
    auto W=[](int s,Id m){return cell(202,s,m);};
    const int a=X(13,2), b=X(13,32), t=X(17,2);
    const int p=cell(205,14,1), q=cell(205,18,2);
    const int z=Z(17,1);
    const Row gamma=M.entry(b,z), delta=M.entry(p,q);
    assert(h(b,z)==1 && h(p,q)==1);
    assert(gamma==Row{216970} && delta==Row{217517});
    const List I{a,b};
    List out;
    append(out,199,14,17);
    append(out,201,14,17);
    direct(I,out);
    for(int j:out){
        Row r=M.entry(a,j);
        plus_in(r,M.entry(b,j));
        assert(r==(j==z?gamma:zero));
    }
    cout<<"PASS X13[34] on Ceta through 17 conditional only on gamma=0"<<endl;
    List inputs=I;
    for(int n:{199,201,203})append(inputs,n,13,17);
    const List test{W(15,32),W(15,64),W(16,8),W(17,1),W(17,2)};
    List full=test; full.push_back(t);
    direct(inputs,full);
    for(int j:full)for(int i:inputs)if(h(i,j))
        for(int k:inputs)assert(!h(k,i));
    for(int i:inputs) {
        int n=P.cells[i].n;
        Row r;
        for(int j:test)plus_in(r,M.entry(i,j));
        // On Y the two X17[2] contributions are identical.  On stem 203
        // neither X test is accessible.  Otherwise exactly one applies.
        if(n==200 || n==201)plus_in(r,M.entry(i,t));
        Row want;
        if(i==b){want=gamma; plus_in(want,delta);}
        if(i==Y(13,4) || i==Y(13,8))want=one;
        assert(r==want);
    }
    cout<<"PASS Ceta smash C(2,eta), five W tests and two X tests,"
          " residual gamma+delta+Y13[4]+Y13[8]"<<endl;
}
