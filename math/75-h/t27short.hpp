// Included in the ordinary early comparison of xicollapse.py.
namespace t27short {
using namespace xicollapse;
void check(const Computation& c) {
    MatrixTest m{c};
    List I,O;
    int q=cell(198,17,16),p=cell(198,18,8);
    append(I,199,13,16);
    projection(I,{q});
    for(int i:I)assert(m.entry(i,q)==(i==Y(14)?one:zero));
    erase(I,Y(14));
    append(O,200,14,17);
    O.push_back(p);
    projection(I,O);
    for(int x:I){
        for(int j:O)if(P.cells[j].n==200&&P.cells[j].s<=16){
            if(j==X(15,16)||j==X(15,256)||j==X(16,2)||j==X(16,4)||j==X(16,8))continue;
            assert(m.entry(x,j).empty());
        }
        Row r=m.entry(x,p);
        for(int j:{2,8,16,32})plus_in(r,m.entry(x,X(17,j)));
        assert(r==((x==Y(15)||x==Y(15,256))?one:zero));
    }
    for(int x:I)for(int z:{Y(15),Y(15,256)})assert(!h(x,z));
    List S{X(15,16),X(15,256)},T;
    append(S,200,16,19);
    append(T,201,16,18);
    T.push_back(Y(20,4));
    projection(S,T);
    for(int x:S)for(int y:T){
        bool ok=(y==Z(17,4)&&x==X(16))||(y==Z(18,16)&&x==X(15,16))
          ||(y==Z(18,32)&&(x==X(17,2)||x==X(17,8)||x==X(17,16)||x==X(17,32)))
          ||(y==Z(18,64)&&(x==X(17,16)||x==X(17,64)))
          ||((y==Z(18,128)||y==Y(20,4))&&x==X(17,16));
        assert(m.entry(x,y)==(ok?one:zero));
    }
    for(int x:S)for(int z:{X(16),X(17,2),X(17,8),X(17,16),X(17,32)})assert(!h(x,z));
    cout<<"PASS top obstruction T27[8] reduces to Y15[1]+[256] from grade 13"<<endl;
}
}
