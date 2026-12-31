namespace l19 {
using namespace sigma;
int T(int s,int b){return cell(198,s,b);}
int Y(int s,int b){return cell(199,s,b);}
int X(int s,int b){return cell(200,s,b);}
int Z(int s,int b){return cell(201,s,b);}
int W(int s,int b){return cell(202,s,b);}
int V(int s,int b){return cell(203,s,b);}
void joint(const List& I,const List& O){
    direct(I,O);
    for(int i:I)for(int j:O)if(h(i,j))
        for(int k:I)assert(!h(k,i));
}
void eta(const Computation& c){
    MatrixTest m{c};
    List I{Z(16,8),Z(16,16),V(15,8),V(15,16)};
    append(I,201,17,19);
    List O{X(20,8)};append(O,202,16,19);
    joint(I,O);
    for(int i:I){
        if(i!=Z(17,2))assert(m.entry(i,X(20,8))==zero);
        // The value on Z(17,2) is fixed by section 20.
        for(int j:O)if(j!=X(20,8)){
            bool bit=(i==Z(16,8)&&j==W(17,32))
                  ||(i==Z(17,2)&&j==W(18,32))
                  ||(i==V(15,8)&&j==W(18,16))
                  ||(i==V(15,16)&&(j==W(17,32)||j==W(18,16)
                                  ||j==W(19,4)||j==W(19,8)));
            assert(m.entry(i,j)==(bit?one:zero));
        }
    }
    cout<<"PASS the lift from 16 gives mask 12 at W19 after adjoining 15"<<endl;
    for(int i:{Y(16,8),Y(16,32)}){
        m.column(i,198,18,i==Y(16,8)?4:8);
        m.column(i,202,17,i==Y(16,8)?0:32);
    }
    m.column(V(15,16),202,17,32);
    cout<<"PASS the two changes in degree 198 and their nu products"<<endl;
}
void nu(const Computation& c){
    using namespace trans13;
    MatrixTest m{c};
    Expansion e(c);
    auto test=[&](int i,int j){return e.substitute(e.row(m.entry(i,j),false));};
    int a=Y(18,2),b=Y(18,32),d=Y(19,2),f=Y(20,2);
    int l=T(22,2),k=T(22,4),p=T(23,4),q=T(23,8);
    List I{a,b,d,f},O;
    append(O,198,19,24);
    ac(I);joint(I,O);
    for(int i:I){
        for(int j:O)if(j!=l&&j!=k&&j!=p&&j!=q)
            assert(m.entry(i,j)==zero);
        assert(test(i,p)==test(i,q));
    }
    assert(sum(test(b,k),test(b,q))==Poly{Row{}});
    assert(m.entry(b,l)==one&&m.entry(d,l)==one&&m.entry(f,l)==zero);
    for(int j:{k,p,q})assert(m.entry(d,j)==zero&&m.entry(f,j)==one);
    m.column(a,202,19,8);
    m.column(b,202,19,0);
    cout<<"PASS nu lift of W19[8] through 25"<<endl;
    // Z22 unit 2 has been replaced by 10.
    I.clear();O={Z(22,1),Z(22,8)};
    append(I,198,19,21);append(O,201,20,21);
    joint(I,O);
    for(int i:I)for(int j:O)assert(m.entry(i,j)==zero);
    int x=W(20,1),y=W(19,2),z=W(19,16);
    for(int i:{x,y,z}){
        if(i!=x)m.column(i,201,21,0);
        for(int j:P.group[201][22]){
            assert(h(i,j)<=1);
            if(i==y&&j==Z(22,2))continue;
            bool bit=(i==x&&j==Z(22,2))||(i==y&&j==Z(22,4))||(i==z&&j==Z(22,16));
            assert(m.entry(i,j)==(bit?one:zero));
        }
    }
    cout<<"PASS nu on degree 198 from 19 is zero through 22 after adjoining 19"<<endl;
}
}
void check(const Computation& c){
    if(first_grade==14)l19::eta(c);else l19::nu(c);
}
