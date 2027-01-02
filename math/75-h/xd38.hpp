namespace xd38 {
using namespace xicollapse;
int T(int s,Id b=1){return cell(198,s,b);}
void marker(const Computation& c){
    MatrixTest m{c};
    List I{Z(17,2)},O;
    append(I,201,18,18);append(I,202,17,18);append(O,201,18,19);
    projection(I,O);
    for(int x:I)for(int y:O)assert(m.entry(x,y)==(x==Z(17,2)&&y==Z(18,128)?one:zero));
    cout<<"PASS 2 Z17[2] is the common marker with no Z19 term"<<endl;
}
#ifdef XD_EARLY
void early38(const Computation& c){
    marker(c);
    MatrixTest m{c};
    trans13::Expansion e(c);
    auto norm=[&](Row r){return e.substitute(e.row(r,false));};
    List S{X(13,2),X(13,4),X(13,32)};
    List I=S;
    append(I,200,14,16);
    for(int x:{X(14,64),X(14,2),X(15,128)})erase(I,x);
    int a=W(13),v=cell(203,12,2);
    I.insert(I.end(),{a,v,W(14,2)});
    List O;append(O,201,12,17);append(O,202,12,15);
    O.insert(O.end(),{W(16),W(16,8),W(17),W(17,2),W(17,4)});
    projection(I,O);
    for(int x:I)for(int y:{X(14,4),a,v,W(14,2)})assert(!h(x,y));
    for(int y:O){
        if(P.cells[y].n!=202)continue;
        Row r;
        for(int x:S){
            plus_in(r,m.entry(x,y));plus_in(r,m.entry(x,y,1));
        }
        Row d;
        if(y==W(15,8)||y==W(15,16))d=one;
        if(y==W(17,2)){
            d=m.entry(X(13,32),Z(17));
            plus_in(d,m.entry(cell(205,14,1),cell(205,18,2)));
        }
        assert(norm(r)==norm(d));
    }
    cout<<"PASS Moore extension on 38 has W17[1]=0 and W17[2]=gamma+delta"<<endl;
    I={Y(13,4)};append(I,199,14,16);append(I,203,13,16);
    O={T(17,16),T(17,4),W(16),W(16,8),W(17),W(17,2),W(17,4)};
    append(O,202,14,15);
    projection(I,O);
    for(int x:I){
        assert(m.entry(x,T(17,16))==(x==Y(14)?one:zero));
        if(x==Y(14))continue;
        assert(m.entry(x,T(17,4))==(x==Y(14,2)?one:zero));
        if(x==Y(14,2))continue;
        for(int y:O)if(P.cells[y].n==202){
            bool nz=(x==Y(13,4)&&(y==W(15,8)||y==W(15,16)||y==W(17,2)))||
            (x==Y(14,32)&&(y==W(15,32)||y==W(17)))||
            (x==Y(15,4)&&(y==W(16,8)||y==W(17,2)))||(x==Y(16)&&y==W(17,4));
            assert(m.entry(x,y)==(nz?one:zero));
        }
    }
    erase(I,Y(14));erase(I,Y(14,2));
    append(I,199,17,19);
    projection(I,{T(20)});
    for(int x:I)assert(m.entry(x,T(20))==(x==Y(16)?one:zero));
    cout<<"PASS nu correction on Y13[4] and individual readings at W17"<<endl;
}
#else
void late38(const Computation& c){
    marker(c);
    MatrixTest m{c};
    List I{Z(18,128)},O{Z(21,2),X(23,2),X(26,2)};
    append(I,201,19,25);append(I,202,17,20);
    projection(I,O);
    Row a=m.entry(Z(20),X(26,2));
    for(int x:I){
        assert(m.entry(x,Z(21,2))==((x==Z(20,16)||x==W(17))?one:zero));
        bool b=x==Z(20)||x==Z(20,4);
        assert(m.entry(x,X(23,2))==(b?one:zero));
        bool j=x==Z(19,2)||x==Z(19,4)||x==Z(19,16)||x==Z(20,16);
        assert(m.entry(x,X(26,2))==(b?a:j?one:zero));
    }
    cout<<"PASS W17[1] reads Z19[2]+[4]+[16] on a Moore bottom lifting through 26"<<endl;
}
#endif
}
