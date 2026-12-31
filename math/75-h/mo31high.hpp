// Use in the same diagram as etaoutput.hpp.
#include "../66-hidden19/sigma_common.hpp"
void check_mo31(const Computation& c){
    using namespace sigma;
    MatrixTest test{c};
    using eta20::Poly;
    using eta20::operator+;
    using eta20::operator*;
    eta20::Expand ex(c);
    auto f=[&](int i,int j){
        assert(h(i,j)<=1);
        return ex.row(test.entry(i,j));
    };
    auto block=[](int n,int a,int b){List l;append(l,n,a,b);return l;};
    auto add=[](List& a,List b){a.insert(a.end(),b.begin(),b.end());};
    auto omit=[](List a,List b){
        for(int i:b){auto it=find(a.begin(),a.end(),i);assert(it!=a.end());a.erase(it);}
        return a;
    };
    auto proj=[&](List a,List b){
        direct(a,b);
        for(int x:a)for(int y:b)if(h(x,y)){
            for(int z:a)assert(!h(z,x));
            for(int z:b)for(int i:a)if(h(i,z))assert(!h(z,x));
        }
    };
    auto B=[](int s,Id i=1){return cell(194,s,i);};
    auto T=[](int s,Id i=1){return cell(195,s,i);};
    auto U=[](int s,Id i=1){return cell(196,s,i);};
    auto V=[](int s,Id i=1){return cell(197,s,i);};
    auto avoid=[&](List a,int y){for(int x:a)assert(!h(x,y));};
    for(int n:{195,196,197,198}){
        int s=n==195?20:n==196?19:18;
        for(int y:{V(20,2),V(21)})for(int x:block(n,s,20))
            if(h(x,y)){
                assert(x==(y==V(21)?U(20):U(19,4)));
                assert(test.entry(x,y)==one);
            }
    }
    assert(h(U(20),V(21))==1&&h(U(19,4),V(20,2))==1);
    List w=block(198,17,17),v=block(197,18,20);
    v.push_back(V(21));
    proj(w,v);
    for(int x:w)for(int y:v)assert(test.entry(x,y).empty());
    avoid(block(195,28,28),T(29,2));
    cout<<"PASS early eta readings on the Moore extension"<<endl;

    // c through 29, with eta zero through 24.
    List C{T(20,16),T(23,8),T(24),T(25),V(19,2)};
    List G=block(194,21,29);
    add(G,block(196,20,24));
    ac(C);proj(C,G);
    for(int y:G){
        Poly z;
        for(int x:C)z=z+f(x,y);
        if(y==B(26)||y==B(29))assert(z==Poly{Row{70955}});
        else assert(z.empty());
    }
    List nu{cell(192,19,1)};
    append(nu,192,20,20);append(nu,196,19,20);
    avoid(nu,T(21));
    cout<<"PASS lift through 29 of T20[16] and first eta and nu tests"<<endl;

    // The later remainder contributes no T24[1,4], T25[1].
    List late=block(195,24,28);
    List cuts{T(24),T(24,4),T(25)},obs{B(26),B(27,16),B(28)};
    proj(late,obs);
    for(int i=0;i<3;++i)for(int x:late)assert(test.entry(x,obs[i])==(x==cuts[i]?one:zero));
    List I{T(20),T(20,16),T(21),T(21,2),T(22,2),T(23,2),T(23,8),T(24),T(25)};
    add(I,omit(late,cuts));
    add(I,omit(block(196,19,28),{U(19,2),U(19,4),U(20),U(20,4),U(20,16),U(21,4)}));
    auto force=[&](List inputs,List outputs){
        assert(inputs.size()==outputs.size());
        proj(I,outputs);
        for(int x:I)for(int i=0;i<(int)inputs.size();++i)
            assert(test.entry(x,outputs[i])==(x==inputs[i]?one:zero));
        I=omit(I,inputs);
    };
    force({U(19,32),U(19)}, {T(21,16),T(22)});
    force({U(20,8),U(21)},{T(22,8),T(24,2)});
    int b=T(25,8),p=T(27),z=T(29,2);
    proj(I,{b,p,z});
    Poly rho=f(U(23),z),nu8=f(U(19,8),b),g=f(U(19,16),z);
    assert(f(U(19,16),b)==eta20::one);
    assert(f(U(19,16),p)==eta20::one);
    assert(f(U(19,8),p)==nu8&&f(U(19,8),z)==nu8*g);
    for(int x:I){
        if(x==U(19,16)||x==U(19,8))continue;
        assert(f(x,b).empty());
        if(P.cells[x].n==196)assert(f(x,z)==rho*f(x,p));
    }
    for(int y:{p,z}){
        Poly val;
        for(int x:C)if(x!=V(19,2))val=val+f(x,y);
        if(y==p)assert(val.empty());else assert(val==Poly{Row{70955}});
    }
    cout<<"PASS both folded Moore rows on all top changes and the residual"<<endl;
}
