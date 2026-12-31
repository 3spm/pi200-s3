namespace l20 {
using namespace trans13;
int Z(int s,int b){return cell(201,s,b);}
int W(int s,int b){return cell(202,s,b);}
void joint(const List& I,const List& O) {
    direct(I,O);
    for(int i:I)for(int j:O)if(h(i,j)){
        for(int k:I)assert(!h(k,i));
        for(int k:O)assert(!h(k,i));
    }
}
void run(const Computation& c){
    MatrixTest m{c};
    for(int s:{17,18}){
        int i=cell(203,s,s==17?1:2);
        List U;append(U,202,s+1,s+3);
        direct({i},U);
        for(int j:U){
            bool t=s==17?j==W(20,2):j==W(21,1)||j==W(21,4)||j==W(21,8);
            assert(m.entry(i,j)==(t?one:zero));
        }
    }
    List B;append(B,202,20,24);
    joint(B,{Z(22,2)});
    for(int i:B)assert(m.entry(i,Z(22,2))==(i==W(20,1)?one:zero));
    B={W(20,4)};append(B,202,21,24);
    joint(B,{Z(24,4),Z(25,32)});
    for(int i:B){
        assert(m.entry(i,Z(24,4))==(i==W(21,2)?one:zero));
        assert(m.entry(i,Z(25,32))==(i==W(21,1)||i==W(21,4)?one:zero));
    }
    List S;append(S,201,24,26);
    for(int j:S)assert(!h(W(23,1),j));
    List I{W(20,4),W(21,8)};
    append(I,202,22,32);
    List O{Z(27,2),Z(28,2),Z(28,4),Z(30,4),Z(30,16),Z(31,2)};
    joint(I,O);
    for(int i:I)assert(!h(i,Z(33,1)));
    Expansion e(c);
    auto a=[&](int i,int k){return e.substitute(e.row(m.entry(i,O[k]),false));};
    auto v=a(W(24,2),3),w=a(W(26,2),4);
    auto row=[&](int i){
        auto b=sum(sum(a(i,5),a(i,4)),sum(a(i,3),a(i,2)));
        return sum(b,sum(product(v,a(i,0)),product(w,a(i,1))));
    };
    Poly r=row(W(23,2));
    for(int i:I){
        if(i==W(23,1))continue;
        bool t=i==W(20,4)||i==W(22,2)||i==W(23,2);
        assert(row(i)==(t?r:Poly{}));
    }
    cout<<"PASS the six joint tests from 20 and their polynomial relation"<<endl;
}
}
void check(const Computation& c){l20::run(c);}
