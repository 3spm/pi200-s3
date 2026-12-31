// Stable placements of the 20 and 21 sources, sole eta coordinate at U28.
#include <set>
namespace eta20 {
using Poly=set<Row>;
const Poly one{Row{}};
Poly operator+(Poly p,const Poly& q){
    for (auto& m:q) if (!p.erase(m)) p.insert(m);
    return p;
}
Poly operator*(const Poly& p,const Poly& q){
    Poly z;
    for(auto& a:p) for(auto& b:q){
        Row m;
        set_union(a.begin(),a.end(),b.begin(),b.end(),back_inserter(m));
        if(!z.erase(m))z.insert(m);
    }
    return z;
}
struct Expand {
    const Computation& c;
    unordered_map<Id,const Row*> aliases;
    explicit Expand(const Computation& c):c(c){
        for(auto& [row,i]:ring.aliases)aliases[i]=&row;
    }
    Poly row(const Row& r){
        Poly z;
        for(Id i:r)z=z+term(i);
        return z;
    }
    Poly raw(Id i){
        if(!i)return one;
        if(aliases.count(i))return row(*aliases.at(i));
        const Row& mon=ring.monomials().at(i);
        if(mon.size()==1){assert(mon[0]==i);return Poly{Row{i}};}
        Poly z=one;
        for(Id j:mon){assert(j<i);z=z*term(j);}
        return z;
    }
    Poly term(Id i){
        if(!c.equations.pivots.count(i))return raw(i);
        Row r=c.equations.pivots.at(i);
        assert(r.back()==i);r.pop_back();return row(r);
    }
    Poly discrepancy(Id i){
        assert(c.equations.pivots.count(i));
        assert(aliases.count(i)||ring.monomials().at(i).size()>1);
        return term(i)+raw(i);
    }
};
}
void check(const Computation& c) {
    using namespace eta20;
    auto id=[](int n,int s,Id b){
        assert(has_single_bit(b));
        return P.index(n,s,countr_zero(b));
    };
    auto B=[&](int s,Id b){return id(194,s,b);};
    auto T=[&](int s,Id b){return id(195,s,b);};
    auto U=[&](int s,Id b){return id(196,s,b);};
    auto V=[&](int s,Id b){return id(197,s,b);};
    auto h=[](int x,int y){return order.height[x][y];};
    auto entry=[&](int x,int y,int bound=1){
        assert(h(x,y)<=bound);
        if(!h(x,y))return Row{};
        int d=P.degree(x,y);
        assert(0<=d&&d<=2);
        auto& p=c.operation(x,y);
        if(p.empty())return Row{};
        assert(p.size()==1&&p.front().first==alg.base[d]);
        return c.equations.reduce(p.front().second);
    };
    assert(entry(T(21,2),U(24,8)).empty());
    if(ETA_PHASE==0){
        cout<<"PASS span three zero before the first refinement"<<endl;
        return;
    }
    assert(!h(T(21,2),U(24,8)));
    assert(entry(T(20,1),B(25,8)).empty());
    if(ETA_PHASE==1){
        cout<<"PASS span five zero before the second refinement"<<endl;
        return;
    }
    assert(!h(T(20,1),B(25,8)));
    Expand e(c);
    auto q=[&](int x,int y,int bound=1){return e.row(entry(x,y,bound));};
    using List=vector<int>;
    auto join=[](List x,const List& y){x.insert(x.end(),y.begin(),y.end());return x;};
    auto block=[](int n,int a,int b){
        List x;
        for(int s=a;s<=b;++s)for(int i:P.group[n][s])x.push_back(i);
        return x;
    };
    auto reach=[&](const List& x,const List& y){
        List r;
        for(int j:y)for(int i:x)if(h(i,j)){r.push_back(j);break;}
        sort(r.begin(),r.end());
        return r;
    };
    auto antichain=[&](const List& v){assert(reach(v,v).empty());};
    auto same=[](List x,List y){
        sort(x.begin(),x.end());sort(y.begin(),y.end());assert(x==y);
    };
    List X={T(20,1),V(22,2),T(21,1),T(21,2),T(22,2),T(23,2),T(23,8),T(24,1),T(25,1)};
    List K={U(26,2),U(27,1),U(28,16)},Z={V(22,4),V(24,1)};
    List Y=reach(X,join(block(194,20,29),block(196,20,25)));
    antichain(X);
    antichain(join(Y,K));
    antichain(Z);
    assert(reach(join(join(Y,K),Z),X).empty());
    assert(reach(join(Y,K),Z).empty()&&reach(Z,Y).empty());
    for(int x:X){
        for(int y:Y)assert(h(x,y)<=1);
        for(int z:Z)if(h(x,z))assert(x==T(21,2)&&h(x,z)==1);
    }
    for(int x:X)for(int y:K){
        if(x==T(21,2)&&y!=U(27,1)){
            List mids;
            for(int z=0;z<(int)P.cells.size();++z)
                if(h(x,z)&&h(z,y))mids.push_back(z);
            same(mids,Z);
            assert(h(x,y)==2);
            for(int z:Z)assert(q(z,y)==one);
        } else assert(h(x,y)<=1);
    }
    for(int m=0;m<2;++m){
        map<int,Poly> col;
        if(!m){col[T(20,1)]=one;col[V(22,2)]=one;}
        else col[T(21,1)]=one;
        auto test=[&](int y,int bound=1){
            Poly r;
            for(auto& [x,t]:col)r=r+t*q(x,y,bound);
            return r;
        };
        auto choose=[&](int x,int y){
            assert(q(x,y)==one&&!col.count(x));
            auto r=test(y);
            col[x]=r;
        };
        choose(T(22,2),B(25,2));
        choose(T(24,1),B(26,1));
        choose(T(25,1),B(28,1));
        choose(T(23,2),B(28,4));
        choose(T(21,2),B(28,8));
        choose(T(23,8),B(26,4));
        for(int y:Y)assert(test(y).empty());
        assert(test(U(27,1)).empty());
        Poly eta=test(U(26,2),2)+test(U(28,16),2);
        cout<<"eta source "<<20+m<<" terms "<<eta.size()<<endl;
        if(m==1){
            assert(col[T(21,2)]==one);
            auto raw=test(B(31,4));
            assert(raw+eta==col[T(22,2)]*e.discrepancy(320622));
            assert(eta.size()==13);
            auto reduced=eta+e.discrepancy(365929);
            assert(reduced.size()==12);
            cout<<"PASS rank test from 21 agrees with the reduced eta coefficient"<<endl;
        }
    }
    List A=reach(X,block(196,26,28));
    same(A,{U(26,2),U(26,16),U(26,32),U(27,1),U(27,2),U(27,4),U(27,16),
            U(28,1),U(28,2),U(28,4),U(28,8),U(28,16)});
    for(int x:A)for(int y:A)if(h(x,y))assert(x==U(26,32)&&y==U(27,16));
    List tests={T(29,32),T(30,2),T(30,4),T(30,16)};
    antichain(tests);assert(reach(tests,A).empty());
    for(int x:A){
        if(x==U(26,32)||x==U(27,16))assert(reach({x},tests).empty());
        assert(q(x,T(29,32))==(x==U(27,2)?one:Poly{}));
        if(x!=U(26,16))assert(q(x,T(30,2))==(x==U(28,1)?one:Poly{}));
        assert(q(x,T(30,4))==(x==U(26,16)?one:Poly{}));
        assert(q(x,T(30,16))==(x==U(28,4)?one:Poly{}));
    }
    assert(reach(block(196,29,29),tests).empty());
    List R={U(26,2),U(26,32),U(27,4),U(27,16),U(28,2),U(28,8)};
    List N={V(24,1),V(24,16),V(24,4),V(25,32),V(25,1),V(26,2)};
    auto last=U(28,16);
    same(reach(N,block(196,25,28)),join(R,{last}));
    for(int i=0;i<(int)R.size();++i){
        for(int j=0;j<i;++j)assert(!h(N[i],R[j]));
        assert(q(N[i],R[i])==one);
        assert(q(N[i],last)==(i==0?one:Poly{}));
    }
    cout<<"PASS removals to the terminal unit 16 at 28"<<endl;
}
