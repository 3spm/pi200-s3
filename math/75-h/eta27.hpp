// eta27.py supplies sigma_common.hpp in both windows.
using namespace sigma;
using Window=pair<List,List>;
void project27(const List& I,const List& O){
    direct(I,O);
    for(int i:I)for(int j:O)if(h(i,j)){
        for(int k:I)assert(!h(k,i));
        for(int k:O)assert(!h(k,i));
    }
}
int U27(int s,int b){return cell(197,s,b);}
int T27(int s,int b){return cell(198,s,b);}
int Y27(int s,int b){return cell(199,s,b);}
int X27(int s,int b){return cell(200,s,b);}
Row add27(Row r,const Row& t){plus_in(r,t);return r;}
void omit27(List& I,int x){assert(count(I.begin(),I.end(),x)==1);I.erase(find(I.begin(),I.end(),x));}

void low27(const Computation& c){
    MatrixTest m{c};
    auto T=T27,Y=Y27,X=X27;
    List I;append(I,199,16,18);
    List O={T(18,4),T(18,8),T(19,8),T(19,16)};
    project27(I,O);
    int masks[4]={152,33,153,96};
    for(int i:I)for(int j=0;j<4;++j){
        auto a=P.cells[i];
        if(m.entry(i,O[j])!=((a.s==16&&(masks[j]>>a.i&1))?one:zero)){
            cerr<<"mismatch "<<a.s<<" "<<a.i<<" "<<j<<" "<<m.entry(i,O[j]).size()<<endl;
        }
        assert(m.entry(i,O[j])==((a.s==16&&(masks[j]>>a.i&1))?one:zero));
    }
    for(int b:{1,32,64})omit27(I,Y(16,b));
    O.clear();append(O,200,17,19);
    project27(I,O);
    for(int i:I)for(int j:O){
        if(j==X(19,2)||j==X(19,4)||j==X(19,8))continue;
        assert(m.entry(i,j)==((j==X(19,1)&&P.cells[i].s==16&&(152>>P.cells[i].i&1))?one:zero));
    }
    cout<<"PASS eta from 16 has only incoming symbols through 19"<<endl;
}

void middle27(const Computation& c){
    MatrixTest m{c};
    auto T=T27,Y=Y27;
    List I={Y(18,1)};append(I,199,19,26);
    List O={T(25,8),T(21,4),T(22,2),T(23,4),T(26,16),T(25,16),T(27,8)};
    List Z={Y(19,4),Y(19,16),Y(19,2),Y(20,2),Y(22,4),Y(22,1)};
    project27(I,O);
    for(size_t j=0;j<O.size();++j){
        for(int i:I)assert(m.entry(i,O[j])==((j<Z.size()&&i==Z[j])?one:zero));
        if(j<Z.size())omit27(I,Z[j]);
    }
    cout<<"PASS Y18 unit 1 through 26 misses T27 unit 8"<<endl;
}

void upper27(const Computation& c){
    MatrixTest m{c};
    auto Q=U27,T=T27,Y=Y27,X=X27;
    List I;append(I,198,27,32);
    for(auto [x,y]:vector<pair<int,int>>{{T(27,4),Q(29,8)},{T(27,1),Q(30,1)},
                     {T(28,2),Q(31,1)},{T(29,1),Q(31,4)}}){
        project27(I,{y});
        for(int i:I)assert(m.entry(i,y)==(i==x?one:zero));
        omit27(I,x);
    }
    int a=T(27,8),b=T(28,1),d=T(27,2),p=T(28,4),q=T(28,8),r=T(30,1);
    List E;append(E,199,28,30);E.push_back(Y(32,2));
    List O=E;
    for(int v:{Q(32,4),Q(33,1),Q(33,2)})O.push_back(v);
    project27(I,O);
    Row k=m.entry(a,Q(33,1)),l=m.entry(d,Q(33,1));
    map<int,Row> want={{a,k},{b,one},{d,l},{p,add27(one,k)},{q,k},{r,one}};
    for(int i:I){
        Row z=add27(m.entry(i,Q(32,4)),m.entry(i,Q(33,2)));
        assert(z==((i==a||i==b)?one:zero));
        assert(m.entry(i,Q(33,1))==want[i]);
        for(int j:E){
            bool hit=
                (j==Y(29,4)&&(i==a||i==b))||
                (j==Y(29,8)&&i==T(28,16))||
                ((j==Y(30,1)||j==Y(30,2))&&i==a)||
                (j==Y(30,16)&&(i==d||i==p||i==q||i==T(28,16)))||
                (j==Y(32,2)&&(i==a||i==r));
            assert(m.entry(i,j)==(hit?one:zero));
        }
    }
    int z=Y(24,1);O.clear();append(O,198,25,28);
    project27({z},O);
    for(int j:O)assert(m.entry(z,j)==(j==d?one:(j==p||j==q)?l:zero));
    List C={X(27,16),X(28,4)};
    project27(C,E);
    for(int i:C)for(int j:E)assert(m.entry(i,j)==(j==(i==C[0]?Y(29,8):Y(30,16))?one:zero));
    I={Y(28,2),Y(28,4)};append(I,199,29,32);
    int f=T(33,1);
    project27(I,{f});
    for(int i:I)assert(m.entry(i,f)==(i==I[0]?add27(k,one):i==I[1]?one:zero));
    cout<<"PASS the two symbols agree through 33 and the two eta tests"<<endl;
    cout<<"PASS same coefficient in the raw test at Y28"<<endl;
}

void bar27(const Computation& c){
    MatrixTest m{c};
    auto T=T27,Y=Y27,X=X27;
    auto Z=[](int s,int b){return cell(201,s,b);};
    List I={T(27,8)};
    append(I,198,28,29);
    omit27(I,T(28,2));omit27(I,T(29,1));
    List O;append(O,198,28,30);
    for(int i:I)for(int j:O)assert(!h(i,j));
    for(int i:P.group[199][27])for(int j:O)assert(!h(i,j));
    for(int i:P.group[200][24])assert(!h(i,X(25,4)));
    for(int i:P.group[200][29])m.column(i,199,31,i==X(29,1)?8:0);
    cout<<"PASS short double, Y27, X25 and X29"<<endl;
    int r=X(27,16),v=X(28,4),u=Z(27,1),z=Z(26,2);
    for(int x:{r,v,u,z})I.push_back(x);
    O.clear();append(O,199,27,30);append(O,200,27,29);O.push_back(X(30,1));
    project27(I,O);
    for(int i:I)for(int j:O) {
        Row q=m.entry(i,j);
        if(P.cells[i].n==198&&P.cells[j].n==200)plus_in(q,m.entry(i,j,1));
        bool b=(i==T(27,8)&&(j==Y(29,4)||j==X(29,8)||j==Y(30,1)||j==Y(30,2)||j==X(30,1)))
             ||(i==T(28,1)&&j==Y(29,4))
             ||((i==T(28,4)||i==T(28,8))&&(j==Y(30,16)||j==X(29,8)))
             ||(i==T(28,16)&&(j==Y(29,8)||j==Y(30,16)))
             ||(i==r&&(j==Y(29,8)||j==X(29,16)))
             ||(i==v&&j==Y(30,16))||(i==u&&j==X(29,8))||(i==z&&j==X(29,16));
        assert(q==(b?one:zero));
    }
    cout<<"PASS the extension of eta to the Moore space through 30"<<endl;
}
