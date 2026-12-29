#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    int y=cell(198,28,16);
    List I;
    append(I,199,25,27);
    direct(I,{y});
    for(int x:I)assert(t.entry(x,y)==
        ((x==cell(199,25,4)||x==cell(199,25,8))?one:zero));
    for(int x:P.group[200][20])t.column(x,199,22,0);
    for(int x:P.group[201][22])t.column(x,200,24,x==cell(201,22,1)?57:0);
    for(int x:P.group[201][26])t.column(x,200,28,x==cell(201,26,1)?2:0);
    for(int b:{1,32}){
        int x=cell(200,21,b);
        t.column(x,199,23,0);
        t.column(x,199,24,b==1?8:16);
    }
    t.column(cell(200,22,2),199,24,4);
    cout<<"PASS Y24 sources, Y25 restriction and second columns for the five-sphere test"<<endl;
}
