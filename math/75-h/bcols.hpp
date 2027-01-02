// Use after the stable comparisons in gauge19.hpp and input19.hpp.
void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    fourth(c);
    change_of_placement(c);
    auto T=[](int s,Id i){return cell(195,s,i);};
    auto B=[](int s,Id i){return cell(194,s,i);};
    auto U=[](int s,Id i){return cell(196,s,i);};
    const int src=cell(201,18,1);
    t.column(src,200,21,1);
    assert(h(src,cell(200,22,2))==1);
    assert(t.entry(src,cell(200,22,2))==one);
    cout<<"PASS third obstruction 1, stable fourth reading B = 1"<<endl;
    int x=T(20,1),a=T(23,2),b=T(23,8),z=T(24,1),u=cell(197,22,2);
    List I{x,a,b,z,u},all,K;
    ac(I);
    for(int i:{1,2,4})assert(!h(x,T(21,i)));
    append(all,194,20,28);
    append(all,196,20,24);
    for(int y:all){
        if(y==B(28,16))continue;
        for(int i:I)if(h(i,y)){K.push_back(y);break;}
    }
    List expected{B(25,8),B(26,1),B(26,4),B(28,1),B(28,4),U(24,2)};
    assert(K==expected);
    ac(K);
    direct(I,K);
    for(int y:K)for(int i:I)assert(!h(y,i));
    Row q=t.entry(x,B(26,4)),r=t.entry(x,B(28,1));
    for(int y:K)for(int i:I){
        Row v;
        if(y==B(26,1) && (i==x||i==z))v=one;
        if(y==B(26,4))v=i==x?q:i==b?one:zero;
        if(y==B(28,1) && (i==x||i==z))v=r;
        if(y==B(28,4) && (i==x||i==a))v=one;
        if(y==U(24,2) && (i==x||i==u))v=one;
        assert(t.entry(i,y)==v);
    }
    t.column(T(26,2),194,28,16);
    cout<<"PASS lift of the old mask 5 with no input at 21 and eta null through 24"<<endl;
}
