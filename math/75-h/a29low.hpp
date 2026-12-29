#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto X=[](int s,int b){return cell(195,s,b);};
    auto Y=[](int s,int b){return cell(196,s,b);};
    auto test=[&](int s,int b,int k,int a){
        int y=cell(194,k,a);
        for(int j=s;j<k;++j) for(int x:P.group[195][j]){
            bool hit=x==X(s,b);
            assert(h(x,y)==int(hit) && t.entry(x,y)==(hit?one:zero));
        }
    };
    assert(P.group[195][17].size()==5);
    test(17,1,20,1);
    test(17,2,19,2);
    for(auto [a,b]:{pair{2,8},pair{16,4},pair{32,16}}){
        int x=Y(14,a);
        for(int j=15;j<17;++j)for(int y:P.group[195][j])assert(!h(x,y));
        t.column(x,195,17,b);
    }
    cout<<"PASS move every stable lift starting at 17 off this layer"<<endl;

    assert(P.group[195][18].size()==4 && P.group[195][19].size()==3);
    test(18,1,20,8);
    test(18,2,22,2);
    test(19,1,21,4);
    List A{Y(15,4),Y(15,16),Y(15,32),Y(16,2)},B;
    append(B,195,16,19);
    direct(A,B);
    Row p=t.entry(A[0],X(18,4));
    for(int x:A)for(int y:B){
        Row expected=zero;
        if(y==X(18,4)||y==X(18,8)||y==X(19,2)||y==X(19,4)){
            if(x==A[0]){
                expected=p;
                if(y==X(19,2))plus_in(expected,one);
            }
            if(x==A[1]&&(y==X(18,8)||y==X(19,4)))expected=one;
            if(x==A[2]&&y!=X(19,4))expected=one;
            if(x==A[3]&&y==X(18,8))expected=one;
        }
        assert(t.entry(x,y)==expected);
    }
    cout<<"PASS stable images at 18 and 19 including unit 4 at 19"<<endl;

    assert(P.group[195][16].size()==8);
    test(16,1,18,1);
    test(16,2,18,8);
    int z=cell(194,18,16);
    for(int x:P.group[195][16])if(x!=X(16,1)){
        assert(h(x,z)<=1);
        assert(t.entry(x,z)==(x==X(16,8)?one:zero));
    }
    for(int x:P.group[196][15])t.column(x,195,17,0);
    for(int x:P.group[195][16]){
        Id b=Id{1}<<P.cells[x].i;
        t.column(x,195,17,b==1?2:(b==16||b==32?16:0));
    }
    t.column(Y(14,4),195,16,244);
    t.column(Y(14,8),195,16,240);
    List Q;
    append(Q,195,13,16);
    direct({Y(12,64)},Q);
    for(int y:Q)assert(t.entry(Y(12,64),y)==(y==X(16,128)?one:zero));
    cout<<"PASS stable reduction to unit 64 at 16 for relative two-torsion"<<endl;
}
