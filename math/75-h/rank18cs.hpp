// A lift at 33 and the ordinary Moore correction from 31.
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    for(int x:P.group[198][37])m.column(x,198,38,0);
    List K;
    append(K,198,34,36);
    direct({Y(33,32)},K);
    for(int y:K)assert(m.entry(Y(33,32),y).empty());
    List I,J{Y(34,32),X(34,2)};
    append(I,200,31,33);
    append(I,201,31,33);
    append(J,200,32,33);
    direct(I,J);
    for(int i:I){
        for(int j:J){
            if(h(i,j))for(int q:I)assert(!h(q,i));
            bool nz=(i==X(31,1)&&(j==Y(34,32)||j==X(34,2)))
                || (j==X(33,32)&&(i==X(31,1)||i==X(31,4)||i==Z(31,4)))
                || (j==X(33,64)&&(i==X(31,2)||i==Z(31,8)));
            assert(m.entry(i,j)==(nz?one:zero));
        }
    }
    for(int y:P.group[199][35]){
        auto bit=1<<P.cells[y].i;
        m.column(y,198,37,(bit==1||bit==8||bit==16)?16:0);
    }
    List U{X(33,1),X(33,4),X(33,16)},V{X(35,1)};
    append(U,200,34,34);
    append(U,201,33,34);
    append(V,199,35,35);
    append(V,200,34,34);
    direct(U,V);
    for(int i:U)for(int j:V){
        if(h(i,j))for(int q:U)assert(!h(q,i));
        Id mask=i==X(33,1)?23:i==X(33,4)?2:i==X(33,16)?4:0;
        bool hit=P.cells[j].n==199 && ((mask>>P.cells[j].i)&1);
        assert(m.entry(i,j)==(hit?one:zero));
    }
    cout<<"PASS the Y35 second kernel and terminal Moore corrections missing X35[1]"<<endl;
    cout<<"PASS lift on Y33[32], zero primary double on T37 and paired Moore correction at 34"<<endl;
}
