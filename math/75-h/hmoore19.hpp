#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto T=[](int s,int b){return cell(195,s,b);};
    auto U=[](int s,int b){return cell(196,s,b);};
    assert(P.group[196][18].size()==4 && P.group[195][19].size()==3);
    List I{U(18,4),U(18,8),T(19,1),T(19,2),T(19,4)};
    List O;
    append(O,195,20,20);
    direct(I,O);
    for(int i=0;i<5;++i)t.column(I[i],195,20,vector<int>{32,0,2,4,32}[i]);
    cout<<"PASS relative Moore projection from 18 to 20"<<endl;

    List A{U(15,16),U(16,2)},B;
    append(B,195,16,19);
    append(B,196,16,17);
    B.insert(B.end(),{U(18,1),U(18,2),U(18,4)});
    direct(A,B);
    for(int x:A)for(int y:B){
        bool nz=y==T(18,8)||y==U(17,16)||
                (x==A[0]&&(y==T(19,4)||y==U(18,4)));
        assert(t.entry(x,y)==(nz?one:zero));
    }
    List C{cell(197,15,8),cell(197,15,64)},D;
    append(D,196,16,18);
    direct(C,D);
    for(int y:D){
        Row v=t.entry(C[0],y);
        plus_in(v,t.entry(C[1],y));
        assert(v==(y==U(18,8)?one:zero));
    }
    cout<<"PASS simultaneous Moore removal in grades 18 and 19"<<endl;
}
