#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    List I,O;
    append(I,201,20,21);
    append(O,201,21,22);
    direct(I,O);
    for(int y:O){
        assert(m.entry(cell(201,20,1),y)==m.entry(cell(201,20,4),y));
        for(int b:{2,8,32})assert(m.entry(cell(201,20,b),y).empty());
        for(int x:P.group[201][21])assert(m.entry(x,y).empty());
    }
    cout<<"PASS ordinary double through 22"<<endl;
    I={cell(200,21,16),cell(200,21,1)};
    append(I,202,20,21);
    int t=cell(201,22,16);
    direct(I,{t});
    for(int x:I)assert(m.entry(x,t)==(x==I.front()?one:zero));
    cout<<"PASS shifted eta readout modulo the second images from 20"<<endl;
}
