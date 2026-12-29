#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto V=[](int s,Id b){return cell(197,s,b);};
    auto T=[](int s,Id b){return cell(198,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    List inputs{T(28,1),T(30,8),Y(29,2),Y(29,1),Y(30,4),Y(30,8)};
    List tests{V(33,1),T(33,4)};
    append(tests,197,29,32);
    append(tests,198,29,32);
    ac(inputs);
    direct(inputs,tests);
    for(int y:tests){
        Row r;
        for(int i=0;i<3;i++)plus_in(r,m.entry(inputs[i],y));
        bool a=(y==T(32,1)), b=(y==T(32,4)), f=(y==T(32,8));
        assert(m.entry(inputs[3],y)==((a || b) ? one:zero));
        assert(m.entry(inputs[4],y)==(b ? one:zero));
        assert(m.entry(inputs[5],y)==(f ? one:zero));
        if(!(a || b || f))
            assert(r==(y==V(33,1) ? one:zero));
    }
    cout<<"PASS relative Moore lift on T28[1] through 32 with tests (1,0) at 33"<<endl;
}
