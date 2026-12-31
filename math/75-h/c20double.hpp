// Read in the same signed window as double32.hpp.
void c20double(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    auto D=[](int s,int i=1){return cell(192,s,i);};
    auto R=[](int s,int i=1){return cell(193,s,i);};
    auto T=[](int s,int i=1){return cell(195,s,i);};
    auto U=[](int s,int i=1){return cell(196,s,i);};
    auto V=[](int s,int i=1){return cell(197,s,i);};
    List I{R(19),R(22),R(22,4),R(24,4)},O;
    append(O,192,20,28);
    ac(I);direct(I,O);
    for(int y:O){
        Row r=t.entry(I[0],y);
        plus_in(r,t.entry(I[1],y));
        if(y!=D(24,8)&&y!=D(26,8)&&y!=D(28,4))assert(r.empty());
        assert(t.entry(I[2],y)==(y==D(24,8)?one:zero));
        assert(t.entry(I[3],y)==(y==D(26,8)?one:zero));
    }
    t.column(D(28,4),191,30,16);
    O.clear();
    append(O,192,20,24);
    append(O,193,20,24);
    direct(I,O);
    for(int i:I)for(int k:O)if(P.cells[k].n==193){
        assert(t.entry(i,k)==((i==R(22)&&k==R(24,2))?one:zero));
    }
    t.column(D(23,2),193,24,2);
    t.column(D(23,2),191,25,0);
    for(int i:P.group[196][24])t.column(i,196,25,i==U(24,16)?8:0);
    t.column(V(23,2),196,25,8);
    t.column(U(23,4),196,24,0);
    t.column(U(23,4),196,25,0);
    assert(P.group[196][23].size()==4 && P.group[196][24].size()==5);
    cout<<"PASS double of the nu factor and correction at 25"<<endl;
    for(int x:P.group[196][29]){
        int v=x==U(29,4)?2:x==U(29,8)?4:0;
        t.column(x,195,31,v);
    }
    List later;append(later,196,29,32);
    direct(later,{T(33,2)});
    for(int x:later)assert(t.entry(x,T(33,2))==(x==U(29)?one:zero));
    for(int i:P.group[196][30])t.column(i,195,32,i==U(30)?4:0);
    for(int i:P.group[196][31])t.column(i,195,33,i==U(31)?8:i==U(31,2)?16:0);
    for(auto [x,s,m]:vector<tuple<int,int,int>>{
           {V(25,8),29,2},{V(27),29,16},{V(26,8),30,2},
           {V(29),31,4},{V(27,16),31,8}}){
        List L;append(L,196,P.cells[x].s+1,s);
        direct({x},L);
        for(int k:L)assert(t.entry(x,k)==(k==U(s,m)?one:zero));
    }
    cout<<"PASS removal of every later symbol through 31"<<endl;
}
