#define check check_earlier_case
#include "c20tri.hpp"
#undef check

void check(const Computation& c){
    using namespace compare_nu;
    Test t(c);
    auto T=[](int s,int b){return cell(0,198,s,b);};
    auto Y=[](int s,int b){return cell(1,199,s,b);};
    auto X=[](int s,int b){return cell(1,200,s,b);};
    auto block=[](vector<int>& a,int k,int n,int lo,int hi){
        for(int s=lo;s<=hi;++s)
            for(int i:P.group[n-2*k][s+k])if(P.stable[i]==k)a.push_back(i);
    };
    auto projection=[](const vector<int>& I,const vector<int>& O){
        vector<int> used,reached;
        for(int i:I)for(int j:O) {
            assert(h(i,j)<=1);
            if(!h(i,j))continue;
            assert(P.degree(i,j)==0);
            for(int x:I)assert(!h(x,i));
            for(int x:O)assert(!h(x,i));
            used.push_back(i);reached.push_back(j);
        }
        anti(used);anti(reached);
    };
    auto val=[&](int i,int j){return h(i,j)?t.get(i,j):Poly{};};

    int r=cell(0,188,26,1), z=cell(0,187,29,1);
    vector<int> I{r},O;
    block(I,0,188,27,28);block(O,0,187,27,29);
    projection(I,O);
    Poly theta=val(r,z);
    for(int i:I)for(int j:O)if(i!=r||j!=z)assert(val(i,j).empty());
    cout<<"PASS the reference third obstruction"<<endl;

    int a=T(27,8),b=T(28,1);
    I={a};O.clear();
    block(I,0,198,28,29);block(I,1,200,27,28);
    block(O,1,199,28,29);O.push_back(Y(30,1));
    projection(I,O);
    for(int i:I)for(int j:O){
        Poly p;
        if(j==Y(29,4)&&(i==a||i==b))p=one;
        if(j==Y(29,8)){
            if(i==a||i==b)continue;
            if(i==T(28,16)||i==X(27,16))p=one;
        }
        if(j==Y(30,1)&&i==a)p=theta;
        assert(val(i,j)==p);
    }
    cout<<"PASS J through 29 and the first coordinate at 30"<<endl;
}
