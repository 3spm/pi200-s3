// Signed matrix access on the three windows for the class in grade 18.
namespace sigma {
using List=vector<int>;
const Row zero,one{0};
int cell(int n,int s,Id m){
    assert(has_single_bit(m));
    return P.index(n,s,countr_zero(m));
}
int h(int x,int y){return order.height[x][y];}
void append(List& v,int n,int a,int b){
    for(int s=a;s<=b;++s)for(int x:P.group[n][s])v.push_back(x);
}
void ac(const List& v){
    for(int x:v)for(int y:v)assert(!h(x,y));
}
void direct(const List& S,const List& D){
    List A,B;
    for(int x:S)for(int y:D)if(h(x,y)){
        assert(h(x,y)==1); A.push_back(x); B.push_back(y);
    }
    ac(A); ac(B);
}
struct MatrixTest{
    const Computation& c;
    Row entry(int x,int y,int k=0)const{
        Row out;
        if(h(x,y)){
            int d=P.degree(x,y), g=P.gap(x,y);
            assert(h(x,y)<=2 && g>0 && g<=max_gap);
            assert(0<=d && d<=c.stored_width(g) && k<alg.count[d]);
            for(auto& [a,q]:c.operation(x,y))
                if(a==alg.base[d]+k)plus_in(out,c.equations.reduce(q));
        }
        return out;
    }
    void column(int x,int n,int t,Id mask)const{
        assert(mask>>P.group[n][t].size()==0);
        for(int y:P.group[n][t]){
            assert(h(x,y)<=1);
            assert(entry(x,y)==((mask>>P.cells[y].i&1)?one:zero));
        }
    }
};
}
