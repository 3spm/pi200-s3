// Use alongside top194.hpp. Verify dimensions, relative products and
// lifts for all the initial symbols of the interval, in the same diagram.
namespace interval194 {
using namespace sigma;
int B(int s,int b){return cell(194,s,b);}
int T(int s,int b){return cell(195,s,b);}
int U(int s,int b){return cell(193,s,b);}
void run(const Computation& c){
    MatrixTest m{c};
    const int sizes[]={4,3,6,4,5,3};
    List I,O,A;
    append(I,194,23,28);append(O,193,23,28);append(A,195,23,28);
    for(int s=23;s<=28;s++)assert(int(P.group[194][s].size())==sizes[s-23]);
    direct(I,O);direct(A,I);
    for(int i:I)for(int j:O)if(h(i,j))for(int t:I)assert(!h(t,i));
    for(int i:A)for(int j:I)if(h(i,j))for(int t:A)assert(!h(t,i));
    int u=B(23,1),v=B(24,4),x=B(23,2),y=B(23,4),z=B(23,8);
    int p=B(25,1),q=B(25,2),e=B(27,8);
    for(int i:I)for(int j:O){
        if(j==U(25,8)||j==U(26,8)){
            bool hit=(j==U(25,8)?i==u:i==v);
            assert(m.entry(i,j)==(hit?one:zero));
        }else if(i!=u&&i!=v){
            bool hit=j==U(28,2)&&(i==x||i==z||i==q);
            hit=hit||(j==U(28,8)&&(i==z||i==p||i==q));
            assert(m.entry(i,j)==(hit?one:zero));
        }
    }
    cout<<"PASS 25 degree-194 units, four scalar restrictions"<<endl;
    Row alpha=m.entry(cell(189,23,1),cell(188,29,4));
    for(int i:A)for(int j:I){
        if(j==B(25,8))assert(m.entry(i,j)==(i==T(23,1)?one:zero));
        if(i==T(23,1)||j==B(28,4))continue;
        Row want;
        if((i==T(23,2)||i==T(23,4))&&(j==B(26,2)||j==B(27,2)||j==B(27,4)))want=one;
        if(i==T(24,8)&&(j==B(26,8)||j==B(27,16)))want=one;
        if((i==T(23,4)||i==T(24,4))&&j==B(27,1))want=one;
        if((i==T(23,2)||i==T(24,4))&&j==B(28,1))want=one;
        if(i==T(23,2)&&j==B(28,2))want=alpha;
        assert(m.entry(i,j)==want);
    }
    // T25[2] pivots on B28[4], as checked also in top194.hpp.
    for(int j:I)assert(m.entry(T(25,2),j)==(j==B(28,4)?one:zero));
    cout<<"PASS incoming ranks through 28 are 0,0,1,2,1,1+alpha"<<endl;
    // One bottom representative of each possible initial basis vector.
    // Only x,y,z need corrections to their bottom or initial top.
    List all=O;all.insert(all.end(),I.begin(),I.end());
    for(int i:I)if(i!=u&&i!=v&&i!=p&&i!=q){
        List S{i};
        if(i==x)S.insert(S.end(),{p,q,T(23,4),T(24,8)});
        if(i==y)S.push_back(T(24,4));
        if(i==z)S.insert(S.end(),{q,T(24,8)});
        if(i==x||i==z||i==e)S.push_back(T(25,2));
        ac(S);direct(S,all);
        for(int j:all){
            Row r;
            for(int a:S)if(a!=T(25,2))plus_in(r,m.entry(a,j));
            if(j!=B(28,4)||(i!=x&&i!=z&&i!=e))assert(r.empty());
        }
        for(int a:S)if(P.cells[a].n==195)for(int j:I)
            if(P.cells[j].s<=P.cells[i].s)assert(!h(a,j));
    }
    cout<<"PASS Moore lifts spanning all 21 possible leading units before incoming images"<<endl;
    for(int n:{193,187}){
        List D;append(D,n,27,27);
        List J;append(J,194,28,28);
        direct(D,J);
        for(int i:D)for(int j:J){
           bool hit=n==193? (i==U(27,8)&&j==B(28,2))||(i==U(27,16)&&j==B(28,4))
                          : (i==cell(187,27,8)&&(j==B(28,2)||j==B(28,4)));
           assert(m.entry(i,j)==(hit?one:zero));
        }
    }
    cout<<"PASS primary eta and sigma products onto the conditional terminal line"<<endl;
}
}
