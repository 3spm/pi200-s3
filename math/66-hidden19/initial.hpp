#include "sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    int a=cell(186,16,1), b=cell(186,16,4), d=cell(186,17,1);
    int x=cell(186,17,8), y=cell(186,18,8), z=cell(186,20,1);
    List I{a,b,d,x,y,z},O;
    append(O,185,17,22);
    ac(I); direct(I,O);
    for(int i:I){
        for(int j:O)if(!(j==cell(185,21,16)||j==cell(185,22,2)||
                           j==cell(185,22,4)||j==cell(185,22,8)))
            assert(m.entry(i,j)==zero);
        auto v=m.entry(i,cell(185,21,16));
        assert(m.entry(i,cell(185,22,2))==v);
        if(i==x||i==y||i==z)assert(v==(i==x?one:zero));
    }
    assert(m.entry(y,cell(185,22,4))==one);
    m.column(z,185,22,8);
    m.column(a,193,17,1);m.column(b,193,17,0);
    cout<<"PASS ordinary lifts through 22 and initial sigma products"<<endl;

    List S,D{cell(184,19,2),cell(184,19,4),cell(185,20,2)};
    for(int n:{185,186})append(S,n,17,19);
    direct(S,D);
    int u=cell(185,17,4),v=cell(185,17,16),w=cell(185,17,8);
    for(int i:S){
        if(P.cells[i].n==185){
            assert(m.entry(i,D[0])==((i==u||i==v)?one:zero));
            assert(m.entry(i,D[1])==(i==v?one:zero));
        }
        assert(m.entry(i,D[2])==((i==v||i==w)?one:zero));
    }
    for(Id bit:{2,32}){
        m.column(cell(185,17,bit),192,18,0);
        m.column(cell(185,17,bit),193,18,0);
    }
    for(int i:P.group[186][17])m.column(i,193,18,i==d?1:0);
    cout<<"PASS restriction and first sigma on the normalized Moore image"<<endl;
}
