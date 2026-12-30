#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    int x=cell(200,24,16), z=cell(201,23,4);
    List I{x,z}, O;
    append(O,200,24,27);
    append(O,199,24,28);
    ac(I); direct(I,O);
    for(int s=25;s<=28;s++)m.column(x,199,s,s==28?8:0);
    for(int s=24;s<=26;s++){
        if(s>24)m.column(x,200,s,s==26?4:0);
        m.column(z,200,s,s==26?4:0);
    }
    for(int y:P.group[200][27]){
        Id b=1u<<P.cells[y].i;
        if(b&(1|4|8|32))continue;
        Row r=m.entry(x,y);
        plus_in(r,m.entry(z,y));
        assert(r==(b==16?one:zero));
    }
    cout<<"PASS common lift on X24[16] has symbol 8 at Y28, double X27[16]."<<endl;
}
