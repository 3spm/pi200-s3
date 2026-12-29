// Include after sigma_common.hpp. Returns the row which must vanish
// by the relative Moore extension in adj201r.md.
inline Row adj201r(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto V=[](int s,Id b){return cell(197,s,b);};
    auto T=[](int s,Id b){return cell(198,s,b);};
    int a=T(28,1), b=T(29,1), f=T(30,1);
    List I{a}, O{V(31,4),V(33,1),T(33,4)};
    append(I,198,29,32);
    append(I,199,28,32);
    direct(I,O);
    ac(O);
    Row r=m.entry(a,T(33,4));
    for(int x:I){
        assert(m.entry(x,O[0])==(x==b ? one:zero));
        assert(m.entry(x,O[1])==((x==a || x==f) ? one:zero));
        assert(m.entry(x,O[2])==(x==a ? r:(x==b || x==f) ? one:zero));
    }
    assert(h(V(26,1),V(31,2))<=1);
    assert(m.entry(V(26,1),V(31,2))==r);
    cout<<"PASS common Moore tests on V31[4], V33[1], T33[4] and equivalent Sq1 entry"<<endl;
    return r;
}
