#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    assert(P.group[185][12].size()==5 && P.group[185][16].size()==5);
    assert(P.group[192][17].size()==3 && P.group[200][16].size()==4);
    for(auto [s,a,b]:{tuple{12,2,38},tuple{12,4,20},tuple{12,8,4},
                        tuple{13,1,115},tuple{13,2,124}}){
        int x=cell(185,s,a);
        List out;
        append(out,184,s+1,17);
        append(out,185,s+1,15);
        if(s==12){
            append(out,186,13,14);
            out.push_back(cell(186,15,8));
        }
        for(int y:out)assert(!h(x,y));
        int y=cell(185,16,1);
        assert(h(x,y)<=1 && t.entry(x,y)==zero);
        t.column(x,200,s+1,b);
    }
    for(int x:P.group[192][17])t.column(x,199,18,0);
    cout<<"PASS ordinary inputs for X13[38,20,4] and X14[115,124], relative obstruction support, right eta and final sigma column"<<endl;

    int y=cell(199,12,2);
    List eta;
    append(eta,198,13,17);
    append(eta,200,13,14);
    direct({y},eta);
    for(int r=13;r<=16;r++) t.column(y,198,r,0);
    for(int z:P.group[198][17]){
        assert(h(y,z)<=1);
        if((1u<<P.cells[z].i)!=4)assert(t.entry(y,z)==zero);
    }
    t.column(y,200,13,0);
    t.column(y,200,14,68);
    t.column(cell(198,17,4),199,18,0);
    cout<<"PASS right eta on Y12[2] to X14[68], obstruction at 17 killed"<<endl;
}
