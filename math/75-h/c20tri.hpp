// A marked comparison with the lower cell of the cone of nu in the stable block.
#include <set>
namespace compare_nu {
using Poly=set<Row>;
const Poly one{Row{}};
void add(Poly& a,const Poly& b) {
    for(auto& m:b)if(!a.erase(m))a.insert(m);
}
Poly product(const Poly& a,const Poly& b) {
    Poly r;
    for(auto& i:a)for(auto& j:b) {
        Row m;
        set_union(i.begin(),i.end(),j.begin(),j.end(),back_inserter(m));
        if(!r.erase(m))r.insert(m);
    }
    return r;
}

struct Test {
    const Computation& c;
    map<Id,const Row*> aliases;
    map<Id,Poly> cache;
    set<Id> vanished;
    Test(const Computation& c):c(c) {
        for(auto& [r,i]:ring.aliases)aliases.emplace(i,&r);
    }
    Poly sum(const Row& q,Id limit=cutoff) {
        Poly p;
        for(Id i:q)if(i!=limit){assert(i<limit);add(p,expand(i));}
        return p;
    }
    Poly expand(Id i) {
        if(!i)return one;
        if(cache.count(i))return cache.at(i);
        Poly p;
        if(auto it=c.equations.pivots.find(i);it!=c.equations.pivots.end()){
            assert(it->second.back()==i);
            p=sum(it->second,i);
        } else if(aliases.count(i))p=sum(*aliases.at(i),i);
        else {
            auto& r=ring.monomials().at(i);
            assert(!r.empty());
            if(r.size()==1){assert(r[0]==i);p.insert(Row{i});}
            else {
                p=one;
                for(Id j:r){assert(j<i);p=product(p,expand(j));}
            }
        }
        return cache[i]=p;
    }
    Poly get(int x,int y,int k=0) {
        int d=P.degree(x,y);
        assert(d>=0&&k>=0&&k<alg.count[d]);
        Poly p;
        for(auto& [u,q]:c.operation(x,y))if(u==alg.base[d]+k)add(p,sum(q));
        Poly r;
        for(auto& m:p)
            if(none_of(m.begin(),m.end(),[&](Id i){return vanished.count(i);}))r.insert(m);
        return r;
    }
};
int cell(int block,int n,int s,Id mask) {
    assert(has_single_bit(mask));
    if(block==1){n-=2;++s;}
    if(block==2){n+=2;s+=4;}
    int i=countr_zero(mask);
    for(int x:P.group[n][s])if(P.stable[x]==block&&i--==0)return x;
    assert(false);
    return -1;
}
int h(int x,int y){return order.height[x][y];}
void anti(const vector<int>& v){
    for(int x:v)for(int y:v)if(x!=y)assert(!h(x,y));
}
}

void check(const Computation& c) {
    using namespace compare_nu;
    Test t(c);
    auto u=[](int s,Id b){return cell(2,196,s,b);};
    auto y=[](Id b){return cell(0,199,21,b);};
    vector<int> initial{y(2),y(4),y(8),y(16)};
    int w=cell(1,203,22,1),v=cell(0,200,21,2);
    auto gauge=[&](int x,int k){
        auto d=P.degree(x,w);
        auto r=P.coboundary(x,w,d,[&](int a,int b,int i){return P.local(a,b,i,0);}).at(k);
        normalize(r);
        return r;
    };
    assert(P.degree(v,w)==2&&t.get(v,w).empty());
    for(int x:initial) {
        assert(P.degree(x,w)==3&&h(x,w)<=1);
        assert(gauge(x,1)==(x==y(2)?gauge(v,0):Row{}));
        Poly p=t.get(x,w,1);
        if(p.empty())continue;
        assert(p.size()==1&&p.begin()->size()==1);
        t.vanished.insert((*p.begin())[0]);
    }
    cout<<"PASS gauge and primary J calibration"<<endl;

    int a=cell(0,199,22,1),b=cell(1,200,23,4);
    vector<int> allowed=initial,chosen=initial;
    chosen.push_back(a);
    for(int s=22;s<=24;++s)for(int x:P.group[199][s])if(P.stable[x]!=2)allowed.push_back(x);
    for(int x:P.group[199][24])if(P.stable[x]==2)allowed.push_back(x);
    anti(chosen);
    for(int x:P.group[199][22])if(P.stable[x]==2)assert(!h(x,u(20,2)));
    vector<int> out{b,u(20,2),u(20,16),u(21,4),u(21,16)};
    anti(out);
    for(int z:out)for(int x:allowed){
        if(find(chosen.begin(),chosen.end(),x)!=chosen.end())assert(h(x,z)<=1);
        else assert(!h(x,z));
        if(z==b&&x!=a)assert(!h(x,z));
    }
    assert(t.get(a,b)==one);
    for(int z:{u(20,2),u(20,16),u(21,4)})assert(!h(a,z));
    for(int x:allowed){
        for(Id v:{1,4,8})assert(!h(x,u(20,v)));
        assert(!h(x,u(21,1)));
    }
    for(int s=21;s<=23;++s)for(int z:P.group[198][s])if(P.stable[z]==2)
        for(int x:allowed)assert(!h(x,z));
    cout<<"PASS joint top projection and early zeros"<<endl;

    int q=cell(2,193,19,1),m=u(20,8),r=u(21,16);
    chosen.push_back(q);
    anti(chosen);
    assert(P.degree(q,m)==4&&h(q,m)==1&&h(m,r)==1&&h(q,r)==2);
    assert(t.get(q,m,0).empty()&&t.get(q,m,1)==one&&t.get(m,r)==one);
    for(int z=0;z<int(P.cells.size());++z)
        if(h(q,z)&&h(z,r))assert(z==m);
    for(Id i:{1,2,4,8,16}){
        int z=u(20,i);
        assert(t.get(q,z)==((i&18)?one:Poly{}));
        for(int x:P.group[195][24])if(P.stable[x]==2)
            assert(t.get(x,u(21,i)).empty());
    }
    assert(!h(q,b)&&!h(q,u(21,1))&&h(q,u(21,4))<=1);
    Poly D=t.get(q,u(21,4)),E=t.get(q,r);
    for(int x:initial){
        Poly C=t.get(x,u(20,2));
        assert(t.get(x,u(20,16))==C);
        assert(t.get(x,u(21,4))==product(C,D));
        assert(t.get(x,r)==product(C,E));
    }
    cout<<"PASS the stable image agrees with zero or nu on both projections"<<endl;
}
