// Signed direct intervals for the outgoing M(196) obstruction.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto x=[](int s,Id b){return cell(196,s,b);};
    auto y=[](int s,Id b){return cell(195,s,b);};
    auto plus=[](Row a,const Row& b){plus_in(a,b);return a;};
    auto bit=[](int a){return Id(1)<<P.cells[a].i;};
    constexpr bool original=max_gap==7;
    assert(original || max_gap==5);
    assert(P.group[196][15].size()==5 && P.group[196][16].size()==9);
    assert(P.group[196][17].size()==8 && P.group[195][20].size()==5);
    List I,O;
    append(I,196,15,18);
    append(O,195,16,19);
    if(original) {I.push_back(x(14,8));append(O,195,15,15);}
    direct(I,O);
    for(int i:I)for(int j:O) if(h(i,j)){
        int t=P.cells[j].s;
        assert((t==18 && (bit(j)&100)) || (t==19 && (bit(j)&(original?7:3))));
    }
    for(int i:I){
        if(original) assert(m.entry(i,y(19,1))==m.entry(i,y(19,4)));
        if(P.cells[i].s==17) m.column(i,195,19,bit(i)==32?(original?7:1):0);
    }
    auto A=[&](int i){return m.entry(i,y(18,32));};
    auto B=[&](int i){return plus(m.entry(i,y(19,2)),original?m.entry(i,y(19,1)):zero);};
    for(int i:P.group[196][16]){
        if(original || bit(i)!=8)
            m.column(i,195,18,bit(i)==8?36:bit(i)==32?64:
                     (bit(i)==16 || (original && bit(i)==128))?4:0);
        if(bit(i)!=8)assert(B(i)==zero);
    }
    if(original){
        assert(B(x(16,8))==one);
        assert(A(x(14,8))==one && B(x(14,8))==one);
        assert(!h(x(14,8),x(15,2)));
        for(Id k:{2,8,16})assert(plus(A(x(15,k)),B(x(15,k)))==one);
        for(int i:P.group[196][18])m.column(i,195,20,bit(i)==8?4:0);
        for(int i:P.group[196][17])if(bit(i)!=32)
            m.column(i,195,20,bit(i)==16?15:bit(i)==128?2:0);
        for(int i:P.group[196][16])if(!(bit(i)&(8|16|32|128))){
            for(int j:P.group[195][19])assert(!h(i,j));
            for(int j:P.group[195][20])if(bit(j)!=2){
                assert(h(i,j)<=1);
                bool hit=bit(i)==64 && (bit(j)&17);
                assert(m.entry(i,j)==(hit?one:zero));
            }
        }
        cout<<"PASS original basis, second and third images, even test on grade 16"<<endl;
        return;
    }
    assert(m.entry(x(16,8),y(18,4))==one);
    assert(m.entry(x(16,8),y(18,64))==zero);
    Row g=plus(A(x(16,8)),one), z=plus(B(x(16,8)),one);
    assert(g==Row{744} && z==Row({294275,294276}));
    assert(A(x(15,16))==one && B(x(15,16))==zero);
    for(int k:{2,8})assert(A(x(15,k))==zero && B(x(15,k))==one);
    assert(A(x(15,1))==one && B(x(15,1))==plus(g,ring.product(g,z)));
    assert(A(x(15,4))==plus(Row{1372},ring.product(g,Row{2962})));
    assert(B(x(15,4))==plus(Row{0,1372},ring.product(z,Row{2962,2965,2970})));
    int i=x(16,128);
    for(int j:P.group[195][19])assert(!h(i,j));
    assert(h(i,y(20,1))<=1 && m.entry(i,y(20,1))==zero);
    cout<<"PASS changed basis, parity identities and remaining grade 16 column"<<endl;
}
