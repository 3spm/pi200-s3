// Include after a32eta20.hpp. All coordinates belong to that common calculation.
namespace etaoutput {
using namespace eta20;
using Cells=vector<int>;
void run(const Computation& c) {
    auto id=[](int n,int s,Id b){
        assert(has_single_bit(b));
        return P.index(n,s,countr_zero(b));
    };
    auto B=[&](int s,Id b){return id(194,s,b);};
    auto T=[&](int s,Id b){return id(195,s,b);};
    auto U=[&](int s,Id b){return id(196,s,b);};
    auto R=[&](int s,Id b){return id(193,s,b);};
    auto h=[](int x,int y){return order.height[x][y];};
    Expand e(c);
    auto entry=[&](int x,int y,int cap=1){
        assert(h(x,y)<=cap);
        if(!h(x,y))return Poly{};
        int d=P.degree(x,y);
        assert(0<=d&&d<=2);
        auto& p=c.operation(x,y);
        if(p.empty())return Poly{};
        assert(p.size()==1&&p.front().first==alg.base[d]);
        return e.row(c.equations.reduce(p.front().second));
    };
    auto block=[](int n,int a,int b){
        Cells x;
        for(int s=a;s<=b;++s)for(int i:P.group[n][s])x.push_back(i);
        return x;
    };
    auto omit=[](Cells x,Cells y){
        Cells r;
        for(int i:x)if(find(y.begin(),y.end(),i)==y.end())r.push_back(i);
        return r;
    };
    auto direct=[&](Cells x,Cells y){
        for(int i:x)for(int j:x)assert(!h(i,j));
        for(int i:y)for(int j:y)assert(!h(i,j));
        for(int i:x)for(int j:y)assert(!h(j,i)&&h(i,j)<=1);
    };
    auto row=[&](Cells x,int y,Cells support){
        Cells a;
        for(int i:x){
            if(h(i,y))a.push_back(i);
            assert(entry(i,y)==(find(support.begin(),support.end(),i)!=support.end()?one:Poly{}));
        }
        direct(a,{y});
    };
    auto var=[](Id i){return Poly{Row{i}};};
    // The three chart arrivals.
    auto third=[&](int n,int s,Id source,Poly value){
        for(int i:block(n,s,s+1))for(int j:block(n-1,s+2,s+3)){
            Poly x;
            if(i==id(n,s,source)&&j==id(n-1,s+3,1))x=value;
            if(n==185&&j==id(184,34,8)&&(i==id(185,31,4)||i==id(185,32,1)))x=one;
            assert(entry(i,j)==x);
        }
    };
    third(166,21,2,var(70932));
    third(185,31,1,var(70943));
    third(189,20,1,one+var(70955));
    map<Id,Poly> known={{70932,one},{70943,one},{70955,{}}};
    auto specialize=[&](const Poly& q){
        Poly a;
        for(auto& m:q){
            Poly term=one;
            for(Id k:m)term=term*(known.count(k)?known.at(k):var(k));
            a=a+term;
        }
        return a;
    };
    auto diff=[&](Id i){return specialize(e.discrepancy(i));};
    auto force=[&](Id i,Id j,Poly value){
        assert(!known.count(j)&&diff(i)==var(j)+value);known[j]=value;
    };
    force(224872,8728,var(836));
    force(298356,196610,one);
    force(256209,195474,{});
    force(258007,195436,{});
    force(258023,195437,{});
    force(303998,238020,{});
    force(399666,329705,{});
    force(260803,197846,var(25988));
    force(276961,243739,{});
    assert(entry(T(25,1),B(30,4))==var(195474));
    Poly d=entry(R(19,1),id(192,26,8));
    assert(d==var(285284));
    cout<<"PASS third columns and nine signed substitutions"<<endl;
    Cells a={T(20,1),T(21,1),T(21,2),T(22,2),T(23,2),T(23,8),T(24,1),T(25,1)};
    Cells o={T(27,1),T(28,4),T(29,2),T(29,8)};
    for(int x:block(195,20,20))assert(!h(x,T(21,1)));
    for(int x:block(195,18,22))assert(!h(x,T(23,1)));
    for(int x:block(196,17,22))assert(!h(x,T(23,1)));
    direct(a,{B(30,4)});
    a.push_back(U(23,1));
    direct(a,o);
    for(int k=0;k<2;++k){
        map<int,Poly> col;
        if(!k)col[T(20,1)]=one;else col[T(21,1)]=one;
        auto test=[&](int y,int cap=1){
            Poly q;
            for(auto& [x,v]:col)q=q+v*entry(x,y,cap);
            return specialize(q);
        };
        auto choose=[&](int x,int y){
            assert(!col.count(x)&&entry(x,y)==one);
            Poly t=test(y);col[x]=t;
        };
        choose(T(22,2),B(25,2));
        choose(T(24,1),B(26,1));
        choose(T(25,1),B(28,1));
        choose(T(23,2),B(28,4));
        choose(T(21,2),B(28,8));
        choose(T(23,8),B(26,4));
        Poly p=col[T(21,2)];
        Poly eta=test(U(26,2),2)+test(U(28,16),2)+(k?Poly{}:one);
        Poly raw=test(B(30,4));
        if(k==0){
            assert(p==specialize(entry(T(20,1),B(28,8))));
            assert(eta+p*d==diff(421034)+diff(455148)+p*diff(365929));
        }else{
            assert(p==one);
            Poly J=test(T(29,2));
            assert(eta+d+J==diff(365929));
            int out=id(189,27,2);
            assert(J==one+specialize(entry(id(190,20,2),out))
                          +col[T(22,2)]*specialize(entry(id(190,21,2),out)));
            assert(J==var(16937)+var(72472)+var(74966)+var(139954)+var(285058)
                                          +var(137289)*var(237992));
            assert(raw==diff(402710)+diff(408095)+diff(428900));
            assert(test(B(30,1)).empty()&&test(B(30,256)).empty());
        }
        Poly w=test(T(27,1));
        assert(w==(k?Poly{}:var(23539)));
        assert(w==test(T(28,4))&&test(T(29,8)).empty());
        assert(entry(U(23,1),T(27,1))==one);
        col[U(23,1)]=w;
        for(int t:{T(27,1),T(28,4),T(29,8)})assert(test(t).empty());
        if(!k)assert(test(T(29,2))==d);
    }
    cout<<"PASS eta(a)=beta d and eta(b)=d plus the doubled row, c_b=0"<<endl;
    // Extending b through 30.
    Cells r=block(194,30,30);
    row(r,R(32,1),{B(30,2)});
    row(r,R(32,2),{B(30,16)});
    row(r,R(32,16),{B(30,128)});
    r=omit(block(194,30,33),{B(30,4),B(30,16)});
    row(r,R(34,8),{B(30,32),B(30,64)});
    for(int y:block(194,28,30))
        assert(entry(T(27,8),y)==(y==B(30,32)||y==B(30,64)?one:Poly{}));
    for(int y:block(194,29,30))
        assert(entry(T(28,1),y)==(y==B(30,8)?one:Poly{}));
    assert(entry(T(27,8),B(31,4)).empty()&&entry(T(28,1),B(31,4)).empty());
    for(int y:block(196,28,28))assert(entry(T(27,8),y).empty());
    cout<<"PASS b lifts through 30 with unchanged eta row"<<endl;
}
}
