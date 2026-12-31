namespace v20 {
using namespace trans13;
int X(int s,int b){return cell(200,s,b);}
int Z(int s,int b){return cell(201,s,b);}
int W(int s,int b){return cell(202,s,b);}

void run(const Computation& c) {
    MatrixTest m{c};
    Expansion e(c);
    auto value=[&](int i,int j){return e.substitute(e.row(m.entry(i,j),false));};
    int u=Z(17,2);
    List I{u};append(I,201,18,18);
    List O;append(O,202,18,19);
    direct(I,O);
    for(int i:I)for(int j:O) {
        assert(m.entry(i,j)==(i==u&&j==W(18,32)?one:zero));
        if(h(i,j))for(int l:I)assert(!h(l,i));
    }
    List x;append(x,200,18,20);
    direct({u},x);
    for(int j:x)assert(m.entry(u,j)==(j==X(20,8)?one:zero));
    cout<<"PASS connecting symbol at 20 and right product through 19"<<endl;

    int a=W(18,32),b=W(19,16),k=W(20,1),f=W(21,2),g=W(21,1);
    int l=Z(24,4),r=Z(24,8),p=Z(25,32),q=Z(26,2);
    int t=Z(22,2),w=Z(22,8);
    I={a,b,k,f,g};
    O.clear();append(O,201,19,26);
    ac(I);
    List J;
    for(int i:I)for(int j:O)if(h(i,j)){
        J.push_back(j);
        for(int h0=0;h0<int(P.cells.size());h0++)if(h(i,h0)&&h(h0,j))
            assert(j==q&&(i==a||i==k)&&(h0==t||h0==w));
    }
    for(int i:J)for(int j:J)if(h(i,j))assert((i==t||i==w)&&j==q);
    for(int i:{t,w}){
        assert(m.entry(i,q)==one);
        for(int j:I)assert(m.entry(j,i)==(j==a||j==k?one:zero));
    }
    auto total=[&](int j){return sum(value(a,j),sum(value(b,j),value(k,j)));};
    for(int j:O){
        assert(m.entry(f,j)==(j==l||j==r?one:zero));
        assert(m.entry(g,j)==(j==p||j==q?one:zero));
        if(j!=l&&j!=r&&j!=p&&j!=q)assert(total(j).empty());
    }
    assert(total(l)==total(r)&&total(p)==total(q));
    cout<<"PASS W18[32] extension, equal rows and common carries to 26"<<endl;

    I.clear();O.clear();
    append(I,200,23,24);
    append(O,200,24,25);
    direct(I,O);
    for(int i:I)for(int j:O)assert(m.entry(i,j)==zero);
    cout<<"PASS double through 25 from 23"<<endl;
}
}
void check(const Computation& c){v20::run(c);}
