// Include sigma_common.hpp in either window before this file.
namespace xicollapse {
using namespace sigma;
int X(int s,Id b=1){return cell(200,s,b);}
int Y(int s,Id b=1){return cell(199,s,b);}
int W(int s,Id b=1){return cell(202,s,b);}
int Z(int s,Id b=1){return cell(201,s,b);}
int A(int s,Id b=1){return cell(194,s,b);}
int L(int s,Id b=1){return cell(195,s,b);}
void projection(const List &I,const List &O){
    direct(I,O);
    for(int x:I)for(int y:O)if(h(x,y))for(int z:I)assert(!h(z,x));
}
void early(const Computation& c){
    MatrixTest m{c};
    int a=W(13),b=W(14,2),v=cell(203,12,2);
    List I{X(13,4),X(13,16),a,b,v};
    append(I,200,14,16);
    for(int u:{X(14,4),X(14,2),X(14,64),X(15,128)})erase(I,u);
    List O{Y(17,8),W(17),W(17,2),W(17,4)};
    append(O,201,12,17);append(O,202,12,16);
    projection(I,O);
    for(int i:I){
        assert(!h(i,X(14,4)));
        for(int w:{a,b,v})assert(!h(i,w));
        auto read=[&](int y){
            Row r=m.entry(i,y);
            if(P.cells[i].n==200&&P.cells[y].n==202)plus_in(r,m.entry(i,y,1));
            return r;
        };
        for(int y:O){
            if(y==Y(17,8)||y==Z(17,4)||y==W(16,2)||y==W(16,4))continue;
            bool ok=(i==a||i==v)&&(y==W(16)||y==W(16,8)||y==W(17,2));
            assert(read(y)==(ok?one:zero));
        }
        if(i!=a)assert(read(Z(17,4))==((i==b||i==X(16))?one:zero));
        Row r=read(W(16,2));plus_in(r,read(W(16,4)));plus_in(r,read(Y(17,8)));
        assert(r==((i==a||i==v)?one:zero));
    }
    for(int w:{W(15),W(16,2)})for(int y:O)if(P.cells[y].n==202)assert(!h(w,y));
    for(int x:P.group[202][16])for(int y:{W(17),W(17,2),W(17,4)})assert(!h(x,y));
    cout<<"PASS low eta extension, W16[6] and W17 tests"<<endl;
    List M{X(13,32),X(15,64),W(12,4),W(13,2)};
    List D=M;
    D.insert(D.end(),{a,b,v,X(14,4)});
    append(D,200,16,16);
    List F;append(F,201,12,17);append(F,202,12,15);
    F.insert(F.end(),{W(16),W(16,8),W(17),W(17,2),W(17,4)});
    projection(D,F);
    for(int y:F){
        if(y==W(15,16)||y==Z(17,4))continue;
        Row r;
        for(int x:M){
            plus_in(r,m.entry(x,y));
            if(P.cells[y].n==202&&P.cells[x].n==200)plus_in(r,m.entry(x,y,1));
        }
        if(y==W(17)){for(int x:M){
            plus_in(r,m.entry(x,W(17,2)));
            if(P.cells[x].n==200)plus_in(r,m.entry(x,W(17,2),1));
        }}else if(y==W(17,2))continue;
        assert(r.empty());
    }
    for(int y:F){
        Row r=m.entry(X(14,4),y);
        if(P.cells[y].n==202)plus_in(r,m.entry(X(14,4),y,1));
        assert(r==(y==W(15,16)?one:zero));
    }
    for(int x:P.group[202][15])for(int y:{W(16),W(16,8),W(17),W(17,2),W(17,4)})assert(!h(x,y));
    cout<<"PASS normalization on X13[32] and X14[68]"<<endl;
    List J{A(17,2)};append(J,194,18,18);append(J,196,17,18);
    List K{L(19,8),L(19,16),Z(19,8),Z(19,16)};
    projection(J,K);
    for(int x:J){
        assert(m.entry(x,L(19,8))==(x==A(18)?one:zero));
        assert(m.entry(x,L(19,16))==(x==A(18,2)?one:zero));
        if(P.cells[x].n==196)continue; // The cone of sigma does not use the eta auxiliary.
        assert(m.entry(x,Z(19,8))==(x==A(18)?one:zero));
        assert(m.entry(x,Z(19,16))==((x==A(18)||x==A(18,2))?one:zero));
    }
    for(int x:P.group[202][17])for(int y:{Z(19,8),Z(19,16)})assert(!h(x,y));
    cout<<"PASS eta-null condition on the sigma representative"<<endl;
}
void late(const Computation& c){
    MatrixTest m{c};
    List I{Z(22,2)},O{X(26,4)};append(I,201,23,25);append(O,201,23,25);
    projection(I,O);
    for(int x:I){
        assert(m.entry(x,X(26,4))==((x==Z(22,2)||x==Z(23,4))?one:zero));
        for(int y:O)if(y!=X(26,4)&&y!=Z(25,32))
            assert(m.entry(x,y)==(x==Z(23,4)&&(y==Z(25)||y==Z(25,4))?one:zero));
    }
    cout<<"PASS relative double on Z22[2] hits Z25[1,4]"<<endl;
}
}
