#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    int gamma=cell(199,30,8);
    m.column(gamma,198,32,8);m.column(gamma,199,32,0);
    List input{cell(200,31,1),cell(200,31,4)};
    List output;
    for(int n:{199,200})append(output,n,32,33);
    direct(input,output);
    for(int x:input)for(int y:output){
        bool hit=y==cell(199,33,8)||y==cell(200,33,32);
        assert(m.entry(x,y)==(hit?one:zero));
    }
    for(int n:{199,200})for(int s:{30,31,32}){
        List I,D;
        append(I,n,s,s);
        append(D,n,s+1,s+1);
        for(int x:I)for(int y:D)assert(!h(x,y));
    }
    cout<<"PASS Moore source and both target tests at 31"<<endl;
    List I;
    append(I,198,33,34);append(I,199,33,34);
    List O{cell(198,35,4),cell(197,35,8)};
    direct(I,O);
    for(int x:I)for(int y:O){
        bool hit=y==O[0]?(x==cell(198,33,32)||x==cell(199,33,16)):
                         (x==cell(198,33,4)||x==cell(198,33,16)||x==cell(198,33,32));
        assert(m.entry(x,y)==(hit?one:zero));
    }
    cout<<"PASS obstruction projection at 35"<<endl;

    for(int x:{cell(200,34,2),cell(200,34,4)})m.column(x,199,36,64);
    I={cell(200,34,2),cell(200,34,4),cell(199,34,8),cell(199,34,32),cell(199,34,64)};
    append(I,199,35,35);append(I,200,35,35);append(I,201,34,35);
    O={cell(200,36,32)};append(O,200,35,35);
    direct(I,O);
    for(int x:I)for(int y:O){
        if(h(x,y))for(int z:I)assert(!h(z,x));
        bool hit=(y==O[0]&&(x==I[1]||x==I[2]||x==I[4]))||
                 (y==cell(200,35,64)&&(x==I[0]||x==I[3]));
        assert(m.entry(x,y)==(hit?one:zero));
    }
    cout<<"PASS relative eR on X34[6]"<<endl;
}
