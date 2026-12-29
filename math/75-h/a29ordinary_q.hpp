#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    assert(left_stem==164);
    assert(P.group[181][12].size()==4 && P.group[181][13].size()==3);
    int a=cell(181,12,1), b=cell(181,12,4);
    List S{a,b}, O;
    append(S,181,13,14);
    append(O,180,13,14);
    append(O,181,13,14);
    for(int x:S)for(int y:O)
        assert(h(x,y)<=1 && t.entry(x,y)==zero);
    int e=cell(182,15,1);
    for(int x:S){
        assert(h(x,e)<=1 && t.entry(x,e)==(x==a?one:zero));
    }
    for(int s=10;s<=13;s++)for(int x:P.group[183][s])assert(!h(x,e));
    cout<<"PASS eta on M181 through 15 including all incoming at the test"<<endl;
    int d=cell(180,15,1), f=cell(181,15,4), r=cell(181,15,32);
    int c1=cell(181,13,1), c4=cell(181,13,4), p=cell(182,12,2);
    append(S,182,12,14);
    for(int x:S){
        for(auto [z,u]:vector<pair<int,int>>{{d,c1},{f,c4},{r,p}})
            assert(h(x,z)<=1 && t.entry(x,z)==((x==u||(z==r && x==a))?one:zero));
    }
    cout<<"PASS bottom and top obstruction tests at 15"<<endl;
    List top{cell(182,12,1),cell(182,12,4),cell(182,13,1)},outputs;
    append(outputs,181,13,15);
    direct(top,outputs);
    Row scale=t.entry(top[0],cell(181,15,8));
    for(int x:top)for(int y:outputs){
        Row value;
        if(y==cell(181,15,8)||y==cell(181,15,16)){
            if(x==top[0])value=scale;
            if(x==top[2])value=one;
        }
        assert(t.entry(x,y)==value);
    }
    cout<<"PASS separate lifts of the stable top inputs from 12"<<endl;
}
