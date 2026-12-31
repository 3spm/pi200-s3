#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto P4=[](int s,int b){return cell(214,s,b);};
    auto W=[](int s,int b){return cell(213,s,b);};
    m.column(P4(21,4),213,23,24);
    m.column(P4(22,1),213,24,8);
    m.column(P4(21,2),213,23,0);
    m.column(P4(21,2),213,24,16);
    for(int b:{1,2,4})m.column(W(24,b),212,26,b==4?5:0);
    for(int b:{1,2})m.column(W(24,b),212,27,1);
    for(int b:{1,2,4,8,16,32})m.column(W(25,b),212,27,b==1?8:b==2?16:0);
    m.column(P4(23,16),213,25,8);
    m.column(P4(23,32),213,25,32);
    for(int y:P.group[213][25]){
        int b=1<<P.cells[y].i;
        assert(h(P4(23,8),y)<=1);
        if(b!=32)assert(m.entry(P4(23,8),y)==(b&28?one:zero));
    }
    cout<<"PASS initial product removal and successive restrictions at 24 and 25"<<endl;
}
