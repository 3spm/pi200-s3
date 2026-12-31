#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto A=[](int s,int i){return cell(215,s,i);};
    auto B=[](int s,int i){return cell(216,s,i);};
    auto C=[](int s,int i){return cell(217,s,i);};
    int i=0;
    for(int x:P.group[216][32]){
        t.column(x,215,34,vector<Id>{2,0,0,0,16}.at(i++));
    }
    assert(i==5 && P.group[216][31].size()==2);
    t.column(B(31,1),215,33,0);
    t.column(B(31,2),215,33,8);
    for(int y:P.group[215][34]){
        int x=B(31,1);
        assert(h(x,y)<=1);
        if(y!=A(34,1))assert(t.entry(x,y)==zero);
    }
    List inputs{B(32,2),B(32,4),B(32,8)};
    append(inputs,216,33,37);
    append(inputs,217,32,35);
    auto inspect=[&](List targets){
        direct(inputs,targets);ac(targets);
        for(int x:inputs)for(int y:targets)if(h(x,y)){
            for(int z:inputs)assert(!h(z,x));
            for(int z:targets)assert(!h(z,x));
        }
    };
    auto line=[&](int y,List units,List free=List{}){
        for(int x:inputs){
            if(find(free.begin(),free.end(),x)!=free.end())continue;
            assert(h(x,y)<=1);
            bool onebit=find(units.begin(),units.end(),x)!=units.end();
            assert(t.entry(x,y)==(onebit?one:zero));
        }
        for(int x:units)assert(find(inputs.begin(),inputs.end(),x)!=inputs.end());
    };
    // Move the product off the first three layers.
    auto cols=[&](int n,int s,int m,int u,List w){
        assert(P.group[n][s].size()==w.size());
        for(int x:P.group[n][s])t.column(x,m,u,w.at(P.cells[x].i));
    };
    cols(216,30,217,31,{4,0,0,0,32,0});
    for(int x:P.group[218][29]){
        for(int y:P.group[217][31]){
            assert(h(x,y)<=1);
            if(y!=C(31,32))assert(t.entry(x,y)==zero);
        }
    }
    for(int x:P.group[216][30])if(x!=B(30,1))
        t.column(x,215,32,x==B(30,8)?4:0);
    cols(217,28,216,30,{0,0,0,0,32,0});
    for(int x:P.group[217][27])for(int y:{B(30,1),B(30,8)})assert(!h(x,y));
    List saved=inputs;
    inputs={B(30,2),B(30,4),B(30,16),B(30,32)};
    append(inputs,216,31,33);
    inspect({A(33,1),A(33,8),A(34,8)});
    line(A(33,1),{B(30,2)});
    line(A(33,8),{B(30,4),B(31,2)});
    line(A(34,8),{},{B(30,4),B(31,2),B(30,16)});
    Row u=t.entry(B(30,4),A(34,8));plus_in(u,t.entry(B(31,2),A(34,8)));
    assert(u==one);
    t.column(C(30,2),216,32,2);
    t.column(C(29,4),216,31,0);
    t.column(C(29,4),216,32,8);

    // An extension through 35 exists whenever the initial mask is 0 or 4.
    inputs=saved;
    erase(inputs,B(32,2));erase(inputs,B(32,8));
    for(int x:inputs)for(int u:{33,34})for(int y:P.group[216][u]){
        if(y==B(34,16))continue;
        assert(!h(x,y));
    }
    inspect({A(36,64),B(34,16),B(35,128),B(35,1),B(35,2),B(35,8),B(35,16)});
    line(A(36,64),{B(33,2),B(33,4),B(33,16),B(34,8)});
    line(B(34,16),{B(33,2),B(33,4),C(32,4)});
    line(B(35,128),{B(33,16),B(34,8),C(32,4)});
    for(int b:{1,2,8,16})line(B(35,b),{});
    cols(217,33,216,35,{320,4,320,32,0,256,0});
    inputs=saved;
    inspect({A(37,2),A(35,16),A(36,32),A(36,64),B(35,2),B(36,2),
             B(35,4),B(36,8),B(34,16)});
    line(A(37,2),{B(32,4),B(33,16)});
    line(A(35,16),{B(33,2),B(33,4)},{B(32,4)});
    line(A(36,32),{B(33,2)});
    line(A(36,64),{B(33,2),B(33,4),B(33,16),B(34,8)});
    line(B(35,2),{B(32,8)});
    line(B(35,4),{B(33,1),C(32,1),C(33,2)});
    line(B(34,16),{B(33,2),B(33,4),C(32,4)});
    line(B(36,8),{C(32,1)});
    line(B(36,2),{B(33,16)},{B(33,1),C(33,2)});
    Row l=t.entry(B(33,1),B(36,2));
    assert(l==t.entry(C(33,2),B(36,2)));
    assert(h(B(31,1),A(34,1))==1 && l==t.entry(B(31,1),A(34,1)));
    List remove{B(32,4),B(32,8),B(33,2),B(33,4),B(33,16),B(34,8),C(32,4)};
    for(int x:inputs)for(int y:remove)assert(!h(x,y));
    for(int y:remove)erase(inputs,y);
    inspect({A(38,1),B(36,64),B(35,64),B(35,256),B(36,8)});
    line(A(38,1),{B(34,1),B(34,16),B(35,128)});
    line(B(36,64),{B(35,128),C(32,1),C(33,32)});
    line(B(35,64),{B(34,1),C(32,1),C(33,1),C(33,4)});
    line(B(35,256),{B(34,16),C(32,1),C(33,1),C(33,4),C(33,32)});
    line(B(36,8),{C(32,1)});
    cout<<"PASS both double projections and the terminal obstruction"<<endl;
}
