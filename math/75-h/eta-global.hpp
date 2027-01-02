// Include after sigma_common.hpp. The lift and the A22 change use lowcs and eta_in.
void eta_global(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto B=[](int s,Id b){return cell(193,s,b);};
    auto A=[](int s,Id b){return cell(194,s,b);};
    auto V=[](int s,Id b){return cell(195,s,b);};
    auto D=[](int s,Id b){return cell(196,s,b);};
    auto project=[](const List& I,const List& T){
        direct(I,T);
        for(int x:I)for(int y:T)if(h(x,y))
            for(int z:I)assert(!h(z,x) && !h(y,z));
    };
    // eta on a through 24, omitting only V24[16].
    List I{A(17,2),A(19,1),A(19,4),D(17,1),D(17,2),D(17,4),
           A(23,1),A(24,4),D(19,1),A(22,1)},T;
    append(T,195,18,24);
    T.erase(find(T.begin(),T.end(),V(24,16)));
    ac(I);project(I,T);
    Row sum;
    for(int y:T){
        Row r;
        for(int j=0;j<6;++j)plus_in(r,m.entry(I[j],y));
        bool bit=y==V(24,1)||y==V(24,2);
        if(bit)plus_in(sum,r);
        else if(y!=V(22,2)) assert(r.empty());
        assert(m.entry(I[6],y).empty() && m.entry(I[7],y).empty());
        assert(m.entry(I[8],y)==(bit||y==V(22,2) ? one : zero));
        assert(m.entry(I[9],y)==(bit ? one : zero));
    }
    assert(sum.empty());
    auto supply=[&](int x,int s,Id mask){
        List J;append(J,195,P.cells[x].s+1,s);
        project(List{x},J);
        for(int t=P.cells[x].s+1;t<s;++t)m.column(x,195,t,0);
        m.column(x,195,s,mask);
    };
    supply(D(22,8),24,16); supply(D(21,1),25,1);
    assert(P.group[195][25].size()==2);
    // c eta vanishes through 28 and the V25 test reads just bit 2.
    I={B(26,2),B(27,2),B(27,4)}; T.clear();
    append(T,194,27,28);
    for(int x:I)for(int y:T)assert(!h(x,y));
    List J;append(J,195,25,27);
    project(J,List{A(28,4)});
    for(int x:J)assert(m.entry(x,A(28,4))==(x==V(25,2)?one:zero));
    // Every null on c through 30 prescribes the same value of B28[4].
    I.push_back(B(28,2));I.push_back(B(28,4));I.push_back(B(28,8));
    append(I,193,29,29); append(I,195,26,29);
    T={A(29,8),A(30,16)};project(I,T);
    Row l=m.entry(V(27,4),T[1]);
    for(int x:I){
        bool v=x==V(27,4)||x==V(27,16);
        assert(m.entry(x,T[0])==(v||x==B(27,2)||x==B(27,4)?one:zero));
        assert(m.entry(x,T[1])==(v?l:(x==B(28,4)?one:zero)));
    }
    cout<<"PASS eta of degree-194 lift through 25 and global zero on c"<<endl;
}
