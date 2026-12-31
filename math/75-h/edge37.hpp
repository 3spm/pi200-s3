#include "../66-hidden19/sigma_common.hpp"
namespace edge37 {
using namespace sigma;
int X(int s,int b){return cell(200,s,b);}
int Z(int s,int b){return cell(201,s,b);}
int W(int s,int b){return cell(202,s,b);}
int V(int s,int b){return cell(203,s,b);}
void joint(const List& I,const List& O){
    direct(I,O);
    for(int i:I)for(int j:O)if(h(i,j))
        for(int k:I)assert(!h(k,i));
}
void long_window(const Computation& c){
    MatrixTest m{c};
    int l=Z(31,2);
    List L{l,Z(34,1)},O;
    append(O,200,32,36);
    O.push_back(X(37,32));
    ac(L);direct(L,O);
    for(int i:L)for(int j:O)if(j!=X(36,4))assert(m.entry(i,j)==zero);
    assert(m.entry(L[1],X(36,4))==one);
    // All predecessors of Z33[1] in the chosen projection are excluded.
    for(int i:L)assert(!h(i,Z(33,1)));
    List B{l};append(B,201,32,33);
    List Q0{X(34,1),X(34,4)};
    joint(B,Q0);
    for(int i:B){
        assert(m.entry(i,Q0[0])==(i==Z(32,1)?one:zero));
        assert(m.entry(i,Q0[1])==(i==Z(32,16)?one:zero));
    }
    B.erase(find(B.begin(),B.end(),Z(32,16)));
    B.push_back(V(31,1));
    List Oe;append(Oe,202,32,33);Oe.push_back(W(34,256));
    joint(B,Oe);
    for(int i:B)for(int j:Oe){
        bool t=(i==l||i==V(31,1))&&j==W(33,4);
        t|=i==Z(33,1)&&j==W(34,256);
        assert(m.entry(i,j)==(t?one:zero));
    }
    List I;append(I,201,33,35);
    List Q{X(35,8),X(35,64),X(36,16),X(37,32)};
    joint(I,Q);
    Row a,b;
    for(int i:I){
        bool x=i==Z(33,1)||i==Z(33,4), y=i==Z(33,8)||i==Z(33,16);
        assert(m.entry(i,Q[0])==(x||y?one:zero));
        assert(m.entry(i,Q[1])==(x?one:zero));
        Row r=m.entry(i,Q[2]);plus_in(r,m.entry(i,Q[3]));
        if(x)plus_in(a,r);
        else if(y)plus_in(b,r);
        else assert(r==zero);
    }
    assert(a==one&&b==zero);
    // The right product of the grade-36 obstruction.
    List top;append(top,200,37,37);
    for(int i:P.group[199][36])for(int j:top){
        bool t=i==cell(199,36,8)&&j==X(37,32);
        assert(m.entry(i,j)==(t?one:zero));
    }
    cout<<"PASS Z31[2] normalized lift and the obstruction through X37"<<endl;
}
void short_window(const Computation& c){
    MatrixTest m{c};
    List L{W(28,2),W(28,4),W(29,2),W(30,2),W(30,4)},O;
    List masks{128,64,10,8,32};
    append(O,201,29,32);
    for(int k=0;k<5;++k){
        int i=L[k];direct({i},O);
        for(int j:O){
            bool t=P.cells[j].s==32&&(masks[k]>>P.cells[j].i&1);
            assert(m.entry(i,j)==(t?one:zero));
        }
        assert(!h(i,Z(33,1)));
    }
    List I{W(26,1),W(28,1),X(29,4)},Q;
    append(I,200,30,32);append(Q,201,27,31);
    joint(I,Q);
    for(int i:I){
        assert(!h(i,Z(33,1)));
        for(int j:Q){
            bool t=i==W(26,1)&&(j==Z(30,16)||j==Z(31,1)||j==Z(31,2));
            t|=i==W(28,1)&&j==Z(31,1);
            t|=i==X(29,4)&&j==Z(30,16);
            assert(m.entry(i,j)==(t?one:zero));
        }
    }
    cout<<"PASS five connecting corrections and the product of a4"<<endl;
}
}
void check(const Computation& c){
    if(first_grade==29)edge37::long_window(c);
    else edge37::short_window(c);
}
