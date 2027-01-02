// Use the same signed coordinates for the two cone extensions.
namespace nuseed {
using namespace sigma;
void test(const Computation& c) {
    MatrixTest m{c};
    auto B=[](int s,Id b=1){return cell(193,s,b);};
    auto X=[](int s,Id b=1){return cell(200,s,b);};
    auto Z=[](int s,Id b=1){return cell(201,s,b);};
    List I{B(26,2),B(27,2),B(27,4),B(28,2),B(28,4),B(28,8)};
    append(I,201,26,28);
    int y=X(29,16);
    for(int x:I)if(h(x,y)){
        for(int z:I) assert(!h(z,x) && !h(y,z));
        if(P.cells[x].n==201)assert(h(x,y)==1);
        for(int z=0;z<(int)P.cells.size();++z)if(h(x,z)&&h(z,y))
            assert(P.cells[z].n!=193 && P.cells[z].n!=201);
    }
    for(int x:I){
        Row r=P.cells[x].n==201 ? m.entry(x,y) : sigcross::cross(c,x,y);
        assert(r==((x==B(28,2) || x==Z(26,2)) ? one : zero));
    }
    // The only input at 26 of the chosen K0 lift is a bottom input.
    for(int n:{202,206})for(int z:P.group[n][27])assert(!h(B(26,2),z));

    // Pull back the obstruction at 34 across F. The two output
    // coordinates have no changes coming from either cell of the cone.
    for(int n:{194,200,202,206})for(int z:P.group[n][34]){
        for(int t:{Z(35,256),cell(205,35,2)}){
            assert(h(z,t)==(z==X(34,2) ? 1 : 0));
            if(h(z,t))for(int j=0;j<alg.count[P.degree(z,t)];++j)
                assert(m.entry(z,t,j)==(j==0?one:zero));
        }
        if(n==194||z==X(34,2)||z==X(34,4))
            m.column(z,201,35,z==X(34,2)?256:0);
    }
    cout<<"PASS paired null at 26 and pullback of the two-layer obstruction"<<endl;
}
}
