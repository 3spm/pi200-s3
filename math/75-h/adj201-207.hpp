// Tests in the same signed window as the Moore factorization at 34.
inline void adj207(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto A=[](int s,Id b){return cell(207,s,b);};
    auto B=[](int s,Id b){return cell(206,s,b);};
    assert(P.group[207][25].size()==6);
    List I{A(25,2),A(25,4),A(25,8),A(25,16),A(25,32)}, O;
    append(I,207,26,31);
    append(O,206,26,28);
    O.push_back(B(29,8));
    direct(I,O);
    for(int x:I){
        bool p=x==A(25,2)||x==A(25,4)||x==A(25,8);
        for(int y:O){
            bool set=(y==B(28,2)&&p)||(y==B(28,8)&&x==A(26,2))
                ||(y==B(29,8)&&(x==A(25,2)||x==A(26,2)));
            assert(m.entry(x,y)==(set?one:zero));
        }
    }
    I.erase(find(I.begin(),I.end(),A(26,2)));
    int v=B(32,32), k=B(30,2);
    List F{B(29,2),B(29,16),B(30,8),B(30,16),v};
    direct(I,F);
    ac(F);
    Row delta=m.entry(A(25,2),v);
    for(int x:I){
        assert(!h(x,k));
        Row r;
        for(int y:F)plus_in(r,m.entry(x,y));
        if(x==A(25,2))plus_in(r,delta);
        assert(r==((x==A(25,2)||x==A(25,4)||x==A(25,8))?one:zero));
    }
    List W{B(29,8),k};
    W.insert(W.end(),F.begin(),F.end());
    List U,V;
    append(U,206,29,31);
    append(V,207,29,31);
    for(int y:W){
        for(int x:U)assert(h(x,y)==int(x==k&&y==v));
        for(int x:V)assert(!h(x,y));
    }
    cout<<"PASS the five simultaneous connecting tests in stem 206"<<endl;
}
