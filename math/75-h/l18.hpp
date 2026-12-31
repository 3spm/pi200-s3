namespace l18 {
using namespace trans13;
int Z(int s,int b){return cell(201,s,b);}
int W(int s,int b){return cell(202,s,b);}
void run(const Computation& c){
    MatrixTest m{c};
    List I;
    append(I,202,18,32);
    const int t=Z(25,32),z=Z(33,1),a=Z(22,2),b=Z(22,8);
    const int f=Z(22,16),g=Z(24,2),r=Z(23,2),s=Z(22,4);
    auto has=[](const List& l,int k){return find(l.begin(),l.end(),k)!=l.end();};
    List parity{W(18,4),W(18,8),W(18,16),W(18,32)};
    List tests{a,b,f,g,r,s,t};
    direct(I,tests);
    for(int i:I)for(int j:tests)if(h(i,j))
        for(int k:I)assert(!h(k,i));
    for(int i:I){
        assert(m.entry(i,r)==(i==W(18,1)?one:zero));
        assert(m.entry(i,s)==(i==W(19,2)?one:zero));
        if(i==W(18,1))continue;
        bool even=has(parity,i)||i==W(20,1);
        assert(m.entry(i,g)==(even?one:zero));
        assert(m.entry(i,a)==(even||i==W(19,1)?one:zero));
        assert(m.entry(i,b)==m.entry(i,a));
        assert(m.entry(i,f)==(i==W(18,32)||i==W(19,1)||i==W(19,16)?one:zero));
    }
    cout<<"PASS four excluded inputs, parity row and bit 16 at 19"<<endl;

    List S=parity;
    for(int i:{W(18,2),W(19,4),W(19,8),W(19,16),W(21,1),W(21,4)})S.push_back(i);
    ac(S);
    for(int i:I)if(h(i,z)||h(i,t)){
        if(i==W(18,1)||i==W(19,1)||i==W(19,2)||i==W(20,1))continue;
        assert(has(S,i));
        for(int k:I)assert(!h(k,i));
    }
    ac({t,z,f,g,r,s});
    for(int j:{a,b}){
        for(int k:{t,f,g,r,s})assert(!h(j,k)&&!h(k,j));
        assert(h(j,z)==1&&m.entry(j,z)==one);
    }
    for(int i:S){
        assert(h(i,z)<=2);
        for(int j=0;j<int(P.cells.size());++j)
            if(h(i,j)&&h(j,z))assert(j==a||j==b);
    }
    Expansion e(c);
    auto value=[&](int i,int j){return e.substitute(e.row(m.entry(i,j),false));};
    assert(m.entry(W(21,1),t)==one);
    Poly H=value(W(21,1),z);
    auto residual=[&](int i){return sum(value(i,z),product(H,value(i,t)));};
    Poly D=residual(W(18,4));
    for(int i:S){
        Poly p=residual(i);
        if(i==W(18,32))p=sum(p,residual(W(19,16)));
        if(i!=W(19,16))assert(p==(has(parity,i)?D:Poly{}));
    }
    cout<<"PASS common residual on 4,8,16,32 and paired carries at 22"<<endl;
}
}
void check(const Computation& c){l18::run(c);}
