#include "tests.hpp"
void check(const Computation& c) {
    for (int x:P.group[199][31]) {
        int y=T(34,2);
        assert(order.height[x][y]<=1);
        assert(c.scalar(x,y)==((unit(x)&3) ? Row{0}:Row{}));
    }
    for (int s:{32,33}) for (int x:P.group[199][s]) assert(!order.height[x][T(34,2)]);
    cout<<"PASS equal bits 1 and 2 for raw cycles at Y31"<<endl;
    int b=T(36,8), f=Y(36,1), a=X(33,2);
    assert(order.height[a][f]<=1);
    Row q=c.scalar(a,f);
    for (int x:P.group[199][31]) {
        assert(order.height[x][b]<=1);
        if(unit(x)!=4) assert(c.scalar(x,b)==(unit(x)==1 ? q : Row{}));
    }
    zero_test(c,32,{b});
    cout<<"PASS T36 bit 8 reads lambda at Y31[1] and zero in later grades"<<endl;
}
