// Included after m38.hpp and <fstream>, with THETA_OUT the temporary exchange file.
void check(const Computation& c) {
    check_m38(c);
    using namespace sigma;
    using trans13::Poly;
    trans13::Expansion e(c);
    MatrixTest mat{c};
    const Poly oneP{Row{}}, zeroP{};
    const auto add=trans13::sum;const auto mul=trans13::product;
    auto raw=[&](int x,int y,int j=0) {
        assert(h(x,y)<=1);
        return mat.entry(x,y,j);
    };
    auto expand=[&](Row r) {return e.substitute(e.row(r,false));};
    auto r=[&](int x,int y){return expand(raw(x,y));};
    auto U=[](int s,Id mask){return cell(183,s,mask);};
    auto J=[](int s,Id mask){return cell(184,s,mask);};
    auto L=[](int s,Id mask){return cell(185,s,mask);};
    auto C=[](int s,Id mask){return cell(186,s,mask);};
    const int a=L(16,2), b=L(17,1), z=C(13,4), f=L(15,16);
    const Poly lambda=r(cell(192,15,2),cell(192,18,1));
    const Poly p=add(add(r(C(12,8),b),r(z,b)),r(C(13,1),b));
    const Poly t2=add(add(r(L(14,1),b),r(L(14,8),b)),add(r(L(14,16),b),r(z,b)));
    const Poly g=add(add(t2,oneP),lambda);
    assert(g==r(C(12,2),a));
    assert(r(z,b)==t2);
    assert(r(L(12,4),a).empty() && r(L(12,4),f).empty());
    // Auxiliary direct gap-two entries. The mixed check below forces q to zero.
    const Poly u=r(C(12,1),cell(188,14,4));
    const Poly v=r(cell(189,13,8),cell(201,15,8));
    const Row q=raw(cell(197,17,2),cell(209,19,2),6);
    assert(!q.empty());
    assert(add(r(J(12,1),b),r(L(12,4),b))
              ==add(mul(p,u),mul(expand(q),add(add(oneP,v),g))));
    List I{J(12,1)};
    append(I,184,13,16);
    direct(I,{U(16,1),U(16,8)});
    for(int x:I){
        assert(r(x,U(16,1))==(x==J(13,1)?oneP:zeroP));
        assert(r(x,U(16,8))==(x==J(13,4)?oneP:zeroP));
    }
    I.push_back(L(12,2));
    append(I,185,15,16);
    append(I,186,12,16);
    direct(I,{b});
    for(int x:I){
        if(x==J(12,1)||x==J(13,1)||x==J(13,4)||x==L(12,2)||
           x==C(12,1)||x==C(12,2))continue;
        Poly t;
        if(x==J(13,2)||x==J(13,8)||x==C(13,1))t=g;
        if(x==J(13,16))t=p;
        if(x==J(14,8))t=add(oneP,lambda);
        if(x==C(12,8))t=add(add(oneP,lambda),p);
        if(x==z)t=t2;
        assert(r(x,b)==t);
    }
    cout<<"PASS cone of (2,eta) with all changes, and the J12[1] identity"<<endl;
    // The two intrinsic readings. No transfer of free signed labels.
    List K{cell(200,15,2)}, O;
    append(K,200,16,18);append(K,202,15,16);
    append(O,199,16,19);append(O,201,16,17);
    const int y=cell(199,19,8),w=cell(201,17,4),x0=K.front(),x1=cell(200,16,1);
    direct(K,{y,w});
    for(int x:K){
        assert(r(x,y)==(x==x0?p:x==x1?oneP:zeroP));
        assert(r(x,w)==(x==x1?oneP:zeroP));
    }
    direct({x0},O);
    for(int t:O)if(t!=y)assert(r(x0,t).empty());
    int h1=cell(193,14,1),h2=cell(193,14,2),out=cell(192,18,1);
    List M{h1,h2},N;
    append(M,193,15,17);append(N,192,15,17);N.push_back(out);
    direct(M,N);
    for(int t:N)if(t!=out)assert(r(h1,t)==r(h2,t));
    for(int x:M)if(x!=h1 && x!=h2)assert(r(x,out).empty());
    assert(r(h1,out)==add(oneP,p) && r(h2,out)==g);
    cout<<"PASS intrinsic readings of p on X15[2] and on U(193,14)[3]"<<endl;
    // Stronger simultaneous test using also bit 4.
    const int a4=L(16,4);
    erase(I,J(13,1));erase(I,J(13,4));
    direct(I,{a,a4,b});
    for(int x:I){
        const bool h4=(x==J(13,2)||x==C(13,1)||x==C(12,8));
        assert(r(x,a4)==(h4?oneP:zeroP));
        if(x==J(12,1)||x==L(12,2)||x==C(12,1)||x==C(12,2))continue;
        assert(r(x,a)==(x==C(13,1)?oneP:zeroP));
    }
    assert(P.group[185][11].empty());
    for(int x:P.group[185][10])
        for(int t:{J(12,1),J(12,2),J(13,2),J(13,16)})assert(!h(x,t));
    for(int x:P.group[184][12])
        for(int t:P.group[184][13])assert(!h(x,t));
    assert(r(C(13,4),a).empty() && r(C(13,4),a4).empty());
    // Export q, u and the common ordinary gap-two matrix.
    // A nonzero name denotes the same coefficient on both diagonals.
    ofstream o(THETA_OUT);
    auto save=[&](const Row& u){
        o<<u.size();
        for(Id k:u)o<<" "<<k;
        o<<"\n";
    };
    save(q);save(raw(C(12,1),cell(188,14,4)));
    for(const auto& [key,F]:c.values[2][0]){
        int x=key>>13,y=key&8191;
        auto& a=P.cells[x];auto& b=P.cells[y];
        if(a.n<182||a.n>204||b.n<182||b.n>204||a.s<9||b.s>20||P.degree(x,y)>14)continue;
        for(const auto& [j,v]:F){
            auto t=c.equations.reduce(v);
            // An empty reduced row still retains the original ordinary edge.
            o<<a.n<<" "<<a.s<<" "<<a.i<<" "<<b.n<<" "<<b.i<<" "<<j<<" ";
            save(t);
        }
    }
    assert(o);
}
