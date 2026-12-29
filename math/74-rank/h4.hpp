// Signed tests for the Moore lift of the square. The three windows are
// independent. No equality between their free variables is used.
#include "../66-hidden19/sigma_common.hpp"

void check(const Computation& c) {
    using namespace sigma;
    MatrixTest t{c};
    auto sel=[](int n,int a,int b) { List l; append(l,n,a,b); return l; };
    auto mask=[](int x) { return Id(1)<<P.cells[x].i; };
    auto col=[&](int x,int n,int a,int b){
        for(int j=a;j<=b;++j)t.column(x,n,j,0);
    };
#if H4_TARGET==1
    // Sphere. The lift on 180.14 uses a single correction at 16.
    int x=cell(180,14,1),z=cell(180,16,2);
    List in{x,z}, out=sel(179,16,19);
    ac(in);direct(in,out);
    col(x,179,16,18);col(z,179,17,18);
    t.column(z,179,19,4);
    for(int y:P.group[179][19])if(mask(y)!=4)assert(t.entry(x,y)==zero);
    for(int i:sel(180,15,16)){
        int y=cell(179,18,16);
        assert(h(i,y)<=1 && t.entry(i,y)==zero);
    }

    // Actual lift with no correction in 16. Its sigma product starts at 18.
    int a=cell(179,15,2);
    col(a,178,16,20);
    for(int j:P.group[179][16])assert(!h(a,j));
    col(a,186,16,17);
    direct({a},sel(186,16,17));

    // The two outputs of the eta product read the same bit.
    in=sel(194,17,19);out=sel(195,18,19);
    out.push_back(cell(195,20,1));
    direct(in,out);
    for(int i:in)for(int y:out)if(h(i,y)){
        bool nonzero=i==cell(194,17,1) && (y==cell(195,19,4)||y==cell(195,20,1));
        assert(t.entry(i,y)==(nonzero?one:zero));
    }
    for(int y:{cell(195,19,4),cell(195,20,1)})
        assert(t.entry(cell(194,17,1),y)==one);
    // On the two-cell Moore source this first boundary acquires bit 8.
    int b=cell(195,18,1);
    t.column(b,195,19,4);
    t.column(b,194,20,8);
    assert(h(b,cell(195,20,1))<=1 && t.entry(b,cell(195,20,1))==zero);
    ac({cell(195,19,4),cell(195,20,1),cell(194,20,1),cell(194,20,8)});
    cout<<"PASS sphere lifts, first sigma, eta and the two-cell correction"<<endl;
#elif H4_TARGET==2
    int m=cell(180,14,1),v=cell(181,14,4),a=cell(179,15,2);
    // m lifts through 19. Its existence forces both parameters to vanish.
    Row r=t.entry(m,cell(179,16,1)),s=t.entry(m,cell(179,17,4));
    auto dies=[&](Row q){
        Row both=r; plus_in(both,s);
        return q==zero||q==r||q==s||q==both;
    };
    direct({m},sel(179,16,17));
    assert(t.entry(m,cell(179,17,8))==zero);
    for(int i:P.group[180][15]){
        assert(!h(m,i));
        t.column(i,179,17,mask(i)==4?10:0);
    }
    col(cell(180,15,2),179,16,19);
    // Through 16 the two top columns agree after this correction.
    List out=sel(181,15,16),mi{m,cell(180,15,1),cell(180,15,8)};
    direct(mi,out);direct({v},out);
    for(int y:out){
        Row expected=y==cell(181,15,16)?one:zero;
        auto q=t.entry(m,y);plus_in(q,expected);
        assert(dies(q) && t.entry(v,y)==expected);
        for(int i:mi)if(i!=m)assert(t.entry(i,y)==zero);
    }
    for(int y:P.group[181][16])assert(!h(a,y));

    // No possible correction on 179.16[2] in the chosen sphere inclusion.
    col(a,178,16,19);
    for(int i:P.group[179][16])assert(!h(a,i));
    int u=cell(178,19,2);
    for(int i:sel(179,16,17)){
        assert(h(i,u)<=1 && t.entry(i,u)==(i==cell(179,16,2)?one:zero));
    }

    // Bottom outputs. The coefficient at 16 is left arbitrary.
    out=sel(180,16,18);
    direct({v},out);
    List ai{a};
    for(int i:sel(179,16,17))if(i!=cell(179,16,2))ai.push_back(i);
    direct(ai,out);
    t.column(a,180,16,16);
    for(int y:out){
        int j=P.cells[y].s;
        Id bit=mask(y);
        if(!(j==16 && bit==16) && !(j==18 && (bit&270)))
            assert(dies(t.entry(v,y)));
        for(int i:ai)if(j>16 && !(j==18 && (bit&268)))
            assert(t.entry(i,y)==zero);
    }
    for(int b:{1,16})t.column(cell(181,16,b),180,18,b==1?4:8);
    cout<<"PASS Moore obstruction through 18 and corrections"<<endl;
#elif H4_TARGET==3
    // The bar test in h4.py deals with the two-edge paths.
    for(int b:{38,40,168,224}){
        Row r;
        for(int y:{cell(195,20,1),cell(195,20,8),cell(195,20,16)})
            bits(b,[&](int i){
                int x=P.index(188,18,i);
                assert(h(x,y)<=2);
                plus_in(r,t.entry(x,y));
            });
        assert(r==zero);
    }
    cout<<"PASS raw secondary Sq8 coefficients on the four symbols"<<endl;
#else
#error "A window must be selected"
#endif
}
