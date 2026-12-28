#include "tests.hpp"
void check(const Computation& c) {
    for (Id b : {4,8}) {
        zero_test(c,21,{T(25,1),T(25,2),T(25,4),T(25,16),T(26,16),T(27,2),T(28,b)});
        zero_test(c,22,{T(25,2),T(25,4),T(25,16),T(27,2),T(28,b)});
    }
    cout<<"PASS T28 bits 4 and 8"<<endl;
    zero_test(c,23,{Y(26,32),Y(29,4)});
    zero_test(c,23,{Y(26,4),Y(26,16),Y(26,32),Y(27,16),Y(31,1)});
    zero_test(c,23,{Y(26,16),Y(26,32),Y(28,8),Y(32,2)});
    cout<<"PASS Y29, Y31 and Y32"<<endl;
    image(c,X(24,16),28,8);
    image(c,X(25,2),28,1);
    image(c,X(27,16),29,8);
    image(c,X(28,4),30,16);
    image(c,X(27,2),31,32,8);
    image(c,X(27,64),31,80,8);
    image(c,X(29,1),31,8);
    cout<<"PASS three incoming images at Y31 and earlier images at Y28 to Y30"<<endl;
}
