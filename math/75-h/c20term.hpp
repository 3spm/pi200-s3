// The grade-23 projection in a marked three-block comparison.
#define check check_shorter_comparison
#include "c20tri.hpp"
#undef check

void check(const Computation& c) {
    using namespace compare_nu;
    Test t(c);
    auto Y=[](int s,int b){return cell(0,199,s,b);};
    auto T=[](int s,int b){return cell(0,198,s,b);};
    auto Z=[](int s,int b){return cell(1,201,s,b);};
    auto X=[](int s,int b){return cell(1,200,s,b);};
    auto R=[](int s,int b){return cell(2,193,s,b);};
    auto D=[](int s,int b){return cell(2,192,s,b);};
    int u=cell(2,196,23,4);
    int x=X(23,4), y=T(26,16), z=T(25,1), v=X(24,4), w=X(24,1), d=D(23,1);
    // The first five tests are on the ordinary part of the top
    // input. The sixth is on the bottom of the cone.
    vector<int> I{Y(21,2),Y(21,4),Y(21,8),Y(21,16),R(19,1)};
    vector<int> O{x,y,z,v,w,d,u};
    for(int i=0;i<int(P.cells.size());++i) {
        auto q=P.cells[i];
        if(q.s>=27)continue;
        if((P.stable[i]==0&&q.n==199&&q.s>=22)
        || (P.stable[i]==1&&q.n==199&&q.s>=22)
        || (P.stable[i]==2&&q.n==199&&q.s>=21)
        || (P.stable[i]==2&&q.n==195&&q.s>=24))I.push_back(i);
    }
    vector<int> used;
    for(int i:I) {
        bool reached=false;
        for(int o:O) {
            assert(h(i,o)<=1);
            if(h(i,o))reached=true;
        }
        if(reached)used.push_back(i);
    }
    anti(used);anti(O);
    for(int i:used) {
        for(int j:I)assert(!h(j,i));
        for(int j:O)assert(!h(j,i));
    }
    auto get=[&](int i,int o){
        if(!h(i,o))return Poly{};
        assert(P.degree(i,o)==(o==u&&P.cells[i].n==195 ? 4 : 0));
        return t.get(i,o);
    };
    Poly f=get(Y(21,2),u);
    for(int i:I)for(int o:O){
        if((i==Y(22,1)||i==Y(22,4)||i==Z(21,1))&&o==u)continue;
        if(i==Y(22,1)&&(o==z||o==w))continue;
        Poly p;
        if(o==x&&i==Y(22,1))p=one;
        if(o==y&&i==Y(22,4))p=one;
        if(o==z&&(i==Y(21,2)||i==Y(22,2)||i==Y(22,4)))p=one;
        if(o==v&&i==Z(21,1))p=one;
        if(o==w&&(i==Y(21,2)||i==Y(21,16)||i==Z(22,1)))p=one;
        if(o==d&&i==R(20,1))p=one;
        if(o==u) {
            if(i==Y(21,2)||i==Y(21,16))p=f;
            if(i==Y(22,2)||i==R(19,1)||i==R(20,1))p=one;
            if(i==Z(22,1)){p=f;add(p,one);}
        }
        assert(get(i,o)==p);
    }
    cout<<"PASS six preliminary tests and the projection to U23[4]"<<endl;
    for(int a:{0,1})for(int b:{0,1}) {
        vector<int> bits;
        if(a)for(int i:{Y(21,2),Y(21,4),Y(22,2)})bits.push_back(i);
        if(b)for(int i:{Y(21,8),Y(21,16),R(19,1)})bits.push_back(i);
        if(a!=b)bits.push_back(Z(22,1));
        for(int o:O) {
            Poly p;
            for(int i:bits)add(p,get(i,o));
            assert(p.empty());
        }
    }
    cout<<"PASS both boundary directions and their sum"<<endl;
}
