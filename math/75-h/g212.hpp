#include "../66-hidden19/sigma_common.hpp"
#include <set>
namespace beta_poly {
using Poly=set<Row>;
const Poly one{Row{}};
void add(Poly &a,const Poly &b){
    for(auto& x:b)if(!a.erase(x))a.insert(x);
}
Poly mul(const Poly &a,const Poly &b){
    Poly c;
    for(auto& x:a)for(auto& y:b){
        Row r;
        set_union(x.begin(),x.end(),y.begin(),y.end(),back_inserter(r));
        if(!c.erase(r))c.insert(r);
    }
    return c;
}
struct Check {
    const Computation& c;
    map<Id,const Row*> aliases;
    map<Id,Poly> memo;
    Check(const Computation& c):c(c) {
        for(auto& [r,i]:ring.aliases)aliases.emplace(i,&r);
    }
    Poly sum(const Row& r,Id limit=cutoff) {
        Poly q;
        for(Id j:r){
            if(j==limit)continue;
            assert(j<limit);add(q,expand(j));
        }
        return q;
    }
    Poly defined(Id i) {
        if(!i)return one;
        if(aliases.count(i))return sum(*aliases.at(i),i);
        const Row& r=ring.monomials().at(i);
        if(r.size()==1){assert(r.front()==i);return Poly{Row{i}};}
        assert(r.size()>1);
        Poly q=one;
        for(Id j:r){assert(j<i);q=mul(q,expand(j));}
        return q;
    }
    const Poly& expand(Id i) {
        if(memo.count(i))return memo.at(i);
        auto it=c.equations.pivots.find(i);
        if(it==c.equations.pivots.end())return memo.emplace(i,defined(i)).first->second;
        assert(it->second.back()==i);
        return memo.emplace(i,sum(it->second,i)).first->second;
    }
};
}

void check(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto W=[](int s,int b){return cell(213,s,b);};
    auto K=[](int s,int b){return cell(212,s,b);};
    auto P4=[](int s,int b){return cell(214,s,b);};
    auto solid=[&](int x,int n,int s,int at,int except=0){
        for(int y:P.group[n][s]){
            if((1<<P.cells[y].i)&except)continue;
            assert(h(x,y)<=1);
            assert(t.entry(x,y)==(((1<<P.cells[y].i)&at)?one:zero));
        }
    };
    auto has=[](const List& L,int x){return count(L.begin(),L.end(),x)!=0;};
    solid(P4(25,1),213,27,64);
    solid(P4(25,4),213,27,8,32|64|128);
    solid(P4(26,32),213,28,16,64|128);
    assert(P.group[213][27].size()==8);
    for(int i:P.group[213][27])if(!has({W(27,2),W(27,8),W(27,64)},i)){
        int b=1<<P.cells[i].i;
        solid(i,212,29,b==1||b==32?64:b==4?16:b==16?32:0);
    }
    int a=W(27,128),b=W(28,64);
    List I{W(27,1),W(27,32),a};append(I,213,28,28);
    direct(I,{K(30,4)});
    for(int v:I)assert(t.entry(v,K(30,4))==(v==W(27,1)?one:zero));
    cout<<"PASS the reduction to unit 128 at 27"<<endl;
    I={a};append(I,213,28,31);I.erase(find(I.begin(),I.end(),W(28,16)));
    int A=K(30,32),B=K(31,1),C=K(32,1),D=K(30,16);
    List Y{A,B,C,D};
    Row q=t.entry(a,A);
    direct(I,Y);ac(Y);
    for(int v:I)for(int y:Y){
        if(y==D)assert(t.entry(v,y)==(v==W(28,8)?one:zero));
        else assert(t.entry(v,y)==(v==a?q:v==b||(y==A&&v==W(28,32))?one:zero));
        if(has({a,b,W(28,8),W(28,32)},v))assert(!h(y,v));
    }
    for(int x:I)for(int v:{a,b,W(28,8),W(28,32)})assert(!h(x,v));
    cout<<"PASS the three preliminary equations and the repeated coefficient"<<endl;

    int X=K(32,8),Z=K(32,16),H=K(33,1),F=K(33,32);
    List J{X,Z,H,F};ac(J);
    I.erase(find(I.begin(),I.end(),W(28,8)));
    I.erase(find(I.begin(),I.end(),W(28,32)));
    List L;
    for(int v:I)for(int y:J)if(h(v,y)){
        L.push_back(v);
        set<int> mid;
        if(has({a,b},v)&&y==X)mid={A,B};
        if(has({a,b},v)&&y==F)mid={A,C};
        assert(h(v,y)==(mid.empty()?1:2));
        for(int k=0;k<int(P.cells.size());++k)
            assert(bool(h(v,k)&&h(k,y))==mid.contains(k));
    }
    ac(L);
    for(int u:L){
        for(int v:I)assert(!h(v,u));
        for(int y:J)assert(!h(y,u));
    }
    for(int j:{A,B,C})for(int y:J){
        bool on=(y==X&&(j==A||j==B))||(y==F&&(j==A||j==C));
        assert(h(j,y)<=1&&t.entry(j,y)==(on?one:zero));
    }
    auto s=t.entry(cell(196,27,1),cell(195,30,1));
    for(int y:P.group[195][30])if(y!=cell(195,30,1))
        assert(t.entry(cell(196,27,1),y).empty());
    auto total=[&](int i){
        Row r;
        for(int y:J)plus_in(r,t.entry(i,y));
        return r;
    };
    for(int v:I)if(v!=a&&v!=b){
        Row r=total(v);
        if(v==W(30,2)){plus_in(r,s);plus_in(r,one);}
        assert(r.empty());
    }
    beta_poly::Check e(c);
    assert(e.sum(total(a))==beta_poly::mul(e.sum(q),e.sum(total(b))));
    cout<<"PASS joint row, middle cells, carries and Boolean identity"<<endl;
}
