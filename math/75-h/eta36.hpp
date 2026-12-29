// Additional signed tests on the high 41 window.
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto V=[](int s,Id b){return cell(197,s,b);};
    auto T=[](int s,Id b){return cell(198,s,b);};
    auto Y=[](int s,Id b){return cell(199,s,b);};
    if constexpr(first_grade==28){
        List S{Y(31,1),Y(31,2),Y(32,8),Y(33,4),Y(33,16)},D;
        append(D,198,32,35);
        ac(S);direct(S,D);
        for(int x:S)for(int y:D){
            if((x==S[0]||x==S[1]) && y==T(34,8))continue;
            if(P.cells[y].s==35 && (x==S[0]||x==S[1]||x==S[2]) && y!=T(35,32))continue;
            bool hit=((x==S[0]||x==S[1]) && y==T(34,2))
                  || (x==S[2] && y==T(34,8))
                  || (x==S[3] && y==T(35,1))
                  || (x==S[4] && y==T(35,4));
            assert(m.entry(x,y)==(hit?one:zero));
        }
        for(int x:{Y(31,1),Y(31,2)}){
            m.column(x,200,32,0);
            m.column(x,200,33,32);
        }
        m.column(Y(33,32),198,35,0);
        m.column(Y(33,32),200,34,0);
        m.column(Y(33,32),200,35,32);
        cout<<"PASS secondary right eta on Y31 units 1 and 2, and Y33 unit 32"<<endl;
        cout<<"PASS direct partial lift tests for Y31[3] through 35"<<endl;
        return;
    }
    assert(P.group[198][35].size()==6 && P.group[198][36].size()==8);
    assert(P.group[199][36].size()==8 && P.group[199][37].size()==8);
    for(int i=0;i<6;i++){
        m.column(T(35,1<<i),199,36,0);
        m.column(T(35,1<<i),199,37,List{4,24,16,32,64,4}[i]);
    }
    for(int i=0;i<8;i++){
        m.column(T(36,1<<i),199,37,i==7?128:0);
        for(auto [out,mask]:{pair{1,4},{8,108},{64,196}})
            assert(m.entry(T(36,1<<i),V(38,out))==((mask>>i&1)?one:zero));
    }
    cout<<"PASS primary and secondary right eta on T35, primary eta and three d2 rows on T36"<<endl;

    List S{Y(32,2),Y(32,4),Y(33,4),Y(33,16)}, D;
    append(D,198,33,35);
    for(Id b:{1,2})D.push_back(T(36,b));
    ac(S);direct(S,D);
    for(int x:S){
        for(int y:D){
            int t=P.cells[y].s;
            if(t==35 && (x==S[0]||x==S[1]) && y!=T(35,32))continue;
            bool hit=(t==34 && y==T(34,8) && (x==S[0]||x==S[1]))
                  || (x==S[2] && y==T(35,1))
                  || (x==S[3] && y==T(35,4));
            assert(m.entry(x,y)==(hit?one:zero));
        }
    }
    m.column(Y(34,2),198,36,16);
    cout<<"PASS direct partial lift of Y32[6] through 35, missed rows 1,2 at T36 and d2(Y34[2])"<<endl;
}
