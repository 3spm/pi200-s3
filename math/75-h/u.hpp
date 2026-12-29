#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto X=[](int s, Id b){return cell(200,s,b);};
    auto Y=[](int s, Id b){return cell(199,s,b);};
    auto Z=[](int s, Id b){return cell(201,s,b);};
    const int a=Z(23,32), b=Z(27,4), u=X(34,2);

    // A raw lift through 31 supported away from the two intervening grades.
    List A{a,b}, B;
    ac(A);
    append(B,200,24,31);
    direct(A,B);
    for (int x:A) {
        for (int s=24;s<=25;++s) for (int z:P.group[201][s]) assert(!h(x,z));
        for (int s=24;s<=31;++s) t.column(x,200,s,s==30 ? 32 : 0);
    }

    // All possible corrections in the lift from grade 26 onward.
    List I{a}, T{X(28,2),X(29,8),X(29,16),X(30,16),X(30,32),
                 X(30,64),X(31,2),X(32,1),X(32,4),u};
    append(I,201,26,33);
    direct(I,T);
    ac(T);
    for (int x:I) {
        string r="0000000000";
        if (x==a)       r="000010000*";
        if (x==Z(26,1)) r="10000**0**";
        if (x==Z(26,2)) r="001000000*";
        if (x==Z(27,1)) r="010*10*01*";
        if (x==b)       r="000010000*";
        if (x==Z(27,8)) r="000100100*";
        if (x==Z(28,8)) r="0000010011";
        if (x==Z(29,1)) r="0000001011";
        if (x==Z(30,1)) r="000000011*";
        assert(r.size()==T.size());
        for (size_t j=0;j<T.size();++j) if (r[j]!='*')
            assert(t.entry(x,T[j])==(r[j]=='1' ? one : zero));
    }

    // Alternate representatives of the two summands in this same gauge.
    auto entry=[&](int x,int y){
        assert(h(x,y)<=1);
        return t.entry(x,y);
    };
    Row p=entry(a,u), q=entry(b,u);
    assert(p==entry(X(23,16),Y(34,32)));
    assert(p==entry(Y(22,16),cell(198,33,4)));
    plus_in(p,one);
    plus_in(q,one);
    assert(p==entry(X(22,8),Y(32,2)));
    assert(p==entry(Y(22,16),Y(32,2)));
    assert(p==entry(cell(198,21,1),cell(197,31,2)));
    assert(q==entry(Y(26,1),Y(32,2)));
    assert(q==entry(Y(26,2),Y(32,2)));
    assert(q==entry(X(24,2),Y(32,2)));
    assert(q==entry(X(27,2),u));
    cout<<"PASS grade-34 incoming test and its alternate expressions"<<endl;
}
