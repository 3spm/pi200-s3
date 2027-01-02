// Columns for the two Moore extensions from layer 31.
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto X=[](int s,Id b){return cell(200,s,b);};
    List I{Y(31,1),Y(31,2),X(31,1),X(31,2),X(31,4)},O;
    append(I,199,32,32);
    append(I,200,32,32);
    append(O,199,32,33);
    direct(I,O);
    for(int x:I)for(int y:O){
        bool nz=y==Y(33,8)&&(x==Y(31,2)||(P.cells[x].n==200&&P.cells[x].s==31));
        assert(m.entry(x,y)==(nz?one:zero));
    }
    for(int x:P.group[199][32]) m.column(x,200,33,0);
    for(int x:P.group[199][33]) m.column(x,200,34,0);
    for(int x:P.group[199][32]) m.column(x,200,34,x==Y(32,1)?0:1<<P.cells[x].i);
    List I2=I;
    I2.erase(I2.begin(),I2.begin()+2);
    append(I2,199,33,33);
    append(I2,200,33,33);
    int f=Y(34,32);
    O.push_back(f);direct(I2,O);
    for(int x:I2)assert(m.entry(x,f)==((x==X(31,1)||x==Y(32,2))?one:zero));
    cout<<"PASS relative Moore tests at 33 and 34, and the eta column at 34"<<endl;
}
