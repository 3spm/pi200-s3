#include <set>
// The test at 31 on the single ordinary input W18[2]. See w18line.md.
// Include l20 in the same diagram. Its check verifies the six-row relation
// on later corrections, using the two geometric identities in l20.md.
namespace w18line {
using namespace sigma;
int Z(int s,int m) { return cell(201,s,m); }
int W(int s,int m) { return cell(202,s,m); }
void run(const Computation& c) {
    MatrixTest m{c};
    int a=W(18,2), b=W(21,1);
    List early{a,b}, low, stem;
    append(low,201,19,26);
    append(stem,202,19,22);
    ac(early); direct(early,low);
    for(int i:early)for(int j:stem)assert(!h(i,j));
    Row k=m.entry(a,Z(25,32));
    for(int j:low) {
        bool pair=(j==Z(25,32)||j==Z(26,2));
        assert(m.entry(a,j)==(pair?k:zero));
        assert(m.entry(b,j)==(pair?one:zero));
    }
    cout<<"PASS W18[2] through 26 with only k W21[1] below 23"<<endl;

    // The other initial directions, excluding bit 1, and the two-layer
    // product which tests the entire image rather than one column.
    assert(P.group[202][18].size()==6 && P.group[201][31].size()==5);
    List first;append(first,202,18,22);
    direct(first,{Z(23,2)});
    for(int i:first){
        if(h(i,Z(23,2)))for(int j:first)assert(!h(j,i));
        assert(m.entry(i,Z(23,2))==(i==W(18,1)?one:zero));
    }
    int r=Z(26,2),l=Z(25,32),j0=Z(22,2),j1=Z(22,8);
    for(int mask:{4,8}){
        int x=W(18,mask),y=W(18,16),z=W(21,2);
        List in{x,y,z,b},reached;
        ac(in);
        for(int i:in)for(int j:low)if(h(i,j)){
            assert(h(i,j)<=2);
            reached.push_back(j);
            if(h(i,j)==2)for(int t=0;t<int(P.cells.size());t++)if(h(i,t)&&h(t,j))
                assert(j==r&&(t==j0||t==j1)&&(i==x||i==y));
        }
        for(int i:reached)for(int j:reached)if(h(i,j))assert((i==j0||i==j1)&&j==r);
        for(int t:{j0,j1}){
            assert(m.entry(t,r)==one);
            for(int i:in)assert(m.entry(i,t)==(i==x||i==y?one:zero));
        }
        auto pair=[&](int j){Row a=m.entry(x,j);plus_in(a,m.entry(y,j));return a;};
        for(int j:low){
            bool q=j==Z(24,4)||j==Z(24,8);
            assert(m.entry(z,j)==(q?one:zero));
            assert(pair(j)==(j==r||j==l?pair(l):q?one:zero));
        }
    }
    cout<<"PASS W18[20] and W18[24] through 26, with cancelling carries"<<endl;
    List M,N;
    append(M,198,30,30);append(N,201,31,31);
    direct(M,N);
    for(int i:M)for(int j:N)
        assert(m.entry(i,j)==(i==cell(198,30,1)&&j==Z(31,2)?one:zero));
    cout<<"PASS right nu from T30[1] detects exactly Z31[2]"<<endl;
    List I=early;
    append(I,202,23,30);
    List T{Z(27,2),Z(28,2),Z(28,4),Z(30,4),Z(30,16),Z(31,2)};
    ac(T);
    set<int> mid, reached;
    for(int i:I) for(int j:T)if(h(i,j)){
        assert(h(i,j)<=2);
        reached.insert(i);
        (void)m.entry(i,j);
        if(h(i,j)==2)for(int r=0;r<int(P.cells.size());++r)
            if(h(i,r)&&h(r,j))mid.insert(r);
    }
    assert((mid==set<int>{W(23,4),W(24,2),W(24,4),Z(23,8),Z(25,32),Z(28,8)}));
    assert((reached==set<int>{a,b,W(23,1),W(23,2),W(23,4),W(24,1),
                              W(24,2),W(24,4),W(25,1),W(26,1),W(26,2)}));
    for(int i:I)for(int j:reached)if(h(i,j))assert(mid.count(j));
    for(int i:I){
        assert(m.entry(i,Z(23,8))==zero && m.entry(i,Z(28,8))==zero);
        if(i!=a&&i!=b)assert(m.entry(i,Z(25,32))==zero);
    }
    for(int j:T)assert(m.entry(Z(25,32),j)==zero);
    // Rows of the five remaining columns in the determinant. For W23[2]
    // the one untested entry follows from P(W23[2])=0 in l20.md.
    Row v=m.entry(W(24,2),T[3]), w=m.entry(W(26,2),T[4]);
    Row d=m.entry(W(23,2),T[0]);
    auto col=[&](int i,const vector<Row>& want){
        assert(want.size()==T.size());
        for(int j=0;j<6;j++)assert(m.entry(i,T[j])==want[j]);
    };
    col(W(24,2),{one,zero,zero,v,zero,zero});
    col(W(26,2),{zero,one,zero,zero,w,zero});
    col(W(25,1),{zero,zero,one,one,zero,zero});
    col(W(23,2),{d,one,zero,m.entry(W(23,2),T[3]),w,one});
    col(W(26,1),{zero,zero,zero,zero,one,one});
    cout<<"PASS determinant columns modulo the proved seventh relation"<<endl;
    cout<<"PASS all six intervals have height at most two, carry contribution zero"<<endl;
    for(int i:{W(28,1),W(29,1)}){
        List end;append(end,201,29,31);direct({i},end);
        for(int j:end)assert(m.entry(i,j)==(j==Z(31,i==W(28,1)?1:16)?one:zero));
    }
    cout<<"PASS both terminal normalizations preserve Z31[2]"<<endl;
}
}
void check(const Computation& c) {l20::run(c);w18line::run(c);}
