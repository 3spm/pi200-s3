namespace e21edge {
using namespace trans13;
int X(int s,int b){return cell(200,s,b);}
int Y(int s,int b){return cell(199,s,b);}
int Z(int s,int b){return cell(201,s,b);}
int W(int s,int b){return cell(202,s,b);}
void joint(const List& I,const List& O) {
    direct(I,O);
    for(int i:I)for(int j:O)if(h(i,j)){
        for(int k:I)assert(!h(k,i));
        for(int k:O)for(int n:I)if(h(n,k))assert(!h(k,i));
    }
}
void run(const Computation& c){
    MatrixTest m{c};
    Expansion e(c);
    auto value=[&](int i,int j){return e.substitute(e.row(m.entry(i,j),false));};
    int a=X(21,16),b=X(22,8),p=X(23,2),q=X(23,4),r=X(23,8);
    int u=W(19,16),v=W(21,2),w=W(21,1);
    List L{a};append(L,200,22,29);
    auto test=[&](int j,List I){
        joint(L,{j});
        for(int i:L){
            bool hit=find(I.begin(),I.end(),i)!=I.end();
            assert(m.entry(i,j)==(hit?one:zero));
        }
    };
    test(Y(24,4),{X(22,2)});
    test(Y(25,1),{X(22,1),X(22,2)});
    L={a,b,X(22,4)};append(L,200,23,29);
    test(Y(27,1),{a,X(24,2)});
    test(Y(28,16),{b,X(24,2)});
    test(Y(26,32),{b,r});
    int f=Y(30,1);
    joint(L,{f});
    for(int i:L)if(i!=b&&i!=q&&i!=r)assert(!h(i,f));
    assert(value(b,f)==sum(value(q,f),value(r,f)));
    for(int i:{p,q,r})for(int j:L)assert(!h(j,i));
    cout<<"PASS lift from 21, the tests through 28 and the row at 30"<<endl;

    List I=L;append(I,200,30,32);
    I.insert(I.end(),{u,v,w});
    append(I,202,23,32);
    List O;append(O,201,20,25);
    int z=Z(33,1),t=Z(25,32);
    O.push_back(z);
    joint(I,O);
    for(int i:I)assert(!h(i,Z(30,1)));
    List E{a,b,p,q,r,u,v,w};
    ac(E);
    for(int i:I)if(find(E.begin(),E.end(),i)==E.end())
        for(int j:O)assert(!h(i,j));
    for(int i:E){
        for(int j:O){
            if(j==z||(i==u&&j==t))continue;
            bool y=false;
            if(i==a)y=j==Z(22,16)||j==Z(23,8)||j==Z(24,1)
                  ||j==Z(25,1)||j==Z(25,4)||j==Z(25,8)||j==Z(25,16);
            if(i==b)y=j==Z(23,32);
            if(i==p||i==r||i==w)y=j==t;
            if(i==q)y=j==Z(25,1)||j==Z(25,4)||j==t;
            if(i==u)y=j==Z(22,16)||j==Z(23,8)||j==Z(23,32)
                    ||j==Z(24,1)||j==Z(24,4)||j==Z(24,8)||j==Z(25,8)||j==Z(25,16);
            if(i==v)y=j==Z(24,4)||j==Z(24,8);
            assert(m.entry(i,j)==(y?one:zero));
        }
    }
    assert(value(p,z)==value(w,z));
    Poly P;
    for(int i:{a,b,q,r,u,v})P=sum(P,value(i,z));
    assert(P==product(value(u,t),value(w,z)));
    cout<<"PASS right product through 25 and both terms of the projection at Z33[1]"<<endl;
}
}
void check(const Computation& c){e21edge::run(c);}
