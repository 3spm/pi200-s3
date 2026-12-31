namespace eq31 {
using namespace sigma;
int D(int s,int b){return cell(196,s,b);}
int Q(int s,int b){return cell(197,s,b);}
int T(int s,int b){return cell(198,s,b);}
int Y(int s,int b){return cell(199,s,b);}
int X(int s,int b){return cell(200,s,b);}
void joint(const List& I,const List& O){
    direct(I,O);
    for(int i:I)for(int j:O)if(h(i,j)){
        for(int k:I)assert(!h(k,i));
        for(int k:O)assert(!h(k,i));
    }
}
void late(const Computation& c){
    MatrixTest m{c};
    auto Z=[](int s,int b){return cell(201,s,b);};
    List R;
    auto row=[&](int j,List A){
        joint(R,{j});
        for(int i:R)assert(m.entry(i,j)==(find(A.begin(),A.end(),i)!=A.end()?one:zero));
    };
    auto col=[&](int s,int i,int j,int mask){
        int x=Z(s,i);List B;append(B,200,s+1,j);
        direct({x},B);
        for(int y:B){
            bool t=P.cells[y].s==j&&(mask>>P.cells[y].i&1);
            assert(m.entry(x,y)==(t?one:zero));
        }
    };
    col(23,1,26,1);col(23,4,26,4);col(23,16,26,8);
    col(24,4,27,1);col(24,2,27,4);col(25,16,27,40);col(25,2,27,32);
    col(25,1,28,3);col(26,1,28,2);col(25,8,28,10);
    col(27,1,29,8);col(26,2,29,16);
    R={X(27,2),X(27,16),X(27,64)};append(R,200,28,30);
    row(Y(29,8),{X(27,16)});row(Y(30,16),{X(28,4)});
    row(Y(31,32),{X(27,2),X(27,16)});
    row(Y(31,64),{X(27,16),X(27,64),X(28,4)});
    R.clear();append(R,200,29,31);
    row(Y(31,8),{X(29,1)});row(Y(32,1),{X(29,2)});
    R.clear();append(R,198,34,35);
    row(Q(36,4),{T(34,1),T(34,4)});row(Q(36,16),{T(34,1),T(34,16)});
    List O;append(O,199,35,35);O.push_back(Y(36,8));
    joint(R,O);
    for(int i:R)for(int j:O)assert(m.entry(i,j)==(i==T(34,16)&&j==Y(36,8)?one:zero));
    for(int i:{Y(31,1),Y(31,16),Y(32,2)}){
        List U;append(U,198,P.cells[i].s+1,34);
        direct({i},U);
        for(int j:U){
            if(i==Y(31,1)&&j==T(34,8))continue;
            bool t=(i==Y(31,1)&&j==T(34,2))||(i==Y(31,16)&&j==T(34,32))||
                   (i==Y(32,2)&&j==T(34,8));
            assert(m.entry(i,j)==(t?one:zero));
        }
    }
    R.clear();append(R,199,28,34);
    joint(R,{T(32,8),T(35,32)});
    for(int i:R){
        assert(m.entry(i,T(32,8))==m.entry(i,T(35,32)));
        assert(m.entry(i,T(35,32))==(i==Y(28,2)||i==Y(30,8)?one:zero));
    }
    R={Q(29,1),Q(29,8)};
    append(R,197,30,34);append(R,199,29,34);
    row(T(35,32),{Q(34,1),Y(30,8)});
    for(int s=29;s<=33;s++)for(int n:{197,198})for(int i:P.group[n][s])
        assert(!h(i,Q(34,1)));
    List last;append(last,198,35,35);
    for(int i:{1,16}){
        direct({Y(33,i)},last);
        for(int j:last)assert(m.entry(Y(33,i),j)==(j==T(35,i==1?1:4)?one:zero));
    }
    cout<<"PASS the extension at 34 and the T35[32] obstruction"<<endl;
}

void more(const Computation& c){
    MatrixTest m{c};
    auto has=[](const List& l,int x){return find(l.begin(),l.end(),x)!=l.end();};
    auto add=[](List& l,int i){if(find(l.begin(),l.end(),i)==l.end())l.push_back(i);};
    for(int k:{6,24}){
        List I=k==6?List{Y(21,2),Y(21,4),Y(22,2),Y(22,16),Y(24,1),Y(26,8)}
                   :List{Y(21,8),Y(21,16),Y(22,16)};
        List C{Y(24,8),Y(25,4),Y(26,1),Y(26,2),Y(27,8)};
        List S=I,A=I;
        for(int i:C)A.push_back(i);
        List O{T(31,2),T(33,4)};
        append(O,198,22,30);
        List B,Z;
        for(int i:A)for(int j:O)if(h(i,j)){
            assert(h(i,j)<=2);
            add(B,j);
            if(h(i,j)==2){
                for(int t=0;t<int(P.cells.size());t++)
                    if(h(i,t)&&h(t,j))add(Z,t);
            }
        }
        List M,L;
        for(int t:Z){
            if(has(O,t))M.push_back(t);
            else assert(has(C,t));
        }
        for(int i:C)if(!has(Z,i))S.push_back(i);
        for(int i:B)if(!has(Z,i))L.push_back(i);
        ac(S);ac(Z);ac(L);
        direct(S,Z);direct(Z,L);
        for(int i:Z)for(int j:S)assert(!h(i,j));
        for(int i:L){
            for(int j:S)assert(!h(i,j));
            for(int j:Z)assert(!h(i,j));
        }
        for(int i:M){
            int cnt=0;
            for(int j:I)if(auto e=m.entry(j,i);e!=zero){assert(e==one);cnt++;}
            assert(cnt==2);
            for(int j:C)assert(!h(j,i));
        }
        auto sum=[&](int j){
            Row e;
            for(int i:I)plus_in(e,m.entry(i,j));
            for(int i:M)plus_in(e,m.entry(i,j));
            return e;
        };
        if(k==24){
            trans13::Expansion e(c);
            auto poly=[&](const Row& r){return e.substitute(e.row(r,false));};
            auto w=sum(T(33,4));
            plus_in(w,sum(T(31,2)));
            plus_in(w,sum(T(28,32)));
            plus_in(w,sum(T(30,2)));
            auto r=poly(m.entry(Y(26,2),T(31,2)));
            assert(poly(w)==trans13::product(r,poly(sum(T(30,2)))));
            cout<<"PASS tau(24) = 0 from the two-step scalar and carry reduction"<<endl;
        }
        for(int j:L){
            if(j!=T(31,2)&&j!=T(33,4)&&j!=T(28,16)){
                if(j==T(28,32)||j==T(29,4))assert(sum(j)==sum(T(28,32)));
                else if(j==T(30,2)||j==T(30,4))assert(sum(j)==sum(T(30,2)));
                else assert(sum(j)==zero);
            }
            for(int i:C){
                assert(h(i,j)<=1);
                if(i==Y(26,2)&&j==T(31,2))continue;
                bool z=(i==Y(24,8)||i==Y(25,4))&&j==T(28,16);
                z|=(i==Y(26,1)||i==Y(26,2))&&(j==T(28,32)||j==T(29,4));
                z|=i==Y(26,2)&&(j==T(30,2)||j==T(30,4));
                z|=i==Y(26,1)&&j==T(33,4);
                z|=i==Y(27,8)&&(j==T(31,2)||j==T(33,4));
                assert(m.entry(i,j)==(z?one:zero));
            }
        }
        for(int j:{T(28,16),T(28,32),T(29,4),T(30,2),T(30,4),T(31,2),T(33,4)})assert(has(L,j));
    }
    List R;append(R,198,31,34);
    auto row=[&](int j,List A){
        joint(R,{j});
        for(int i:R)assert(m.entry(i,j)==(has(A,i)?one:zero));
    };
    row(Q(33,8),{T(31,4)});
    row(Q(33,16),{T(31,8)});
    row(Q(34,8),{T(31,1),T(31,2)});
    for(int i:{T(31,4),T(31,8)})R.erase(find(R.begin(),R.end(),i));
    row(Q(35,16),{T(31,16),T(31,32)});
    R.clear();append(R,198,32,33);
    row(Q(34,16),{T(32,2)});
    for(int x:{Y(29,2),Y(29,1),Y(30,4),Y(30,8)}){
        int grade=x==Y(29,2)?31:32;
        int mask=grade==31?48:x==Y(29,1)?5:x==Y(30,4)?4:8;
        List A;append(A,198,P.cells[x].s+1,grade);A.push_back(T(33,4));
        joint({x},A);
        for(int j:A){
            bool v=P.cells[j].s==grade&&(mask>>P.cells[j].i&1);
            assert(m.entry(x,j)==(v?one:zero));
        }
    }
    cout<<"PASS both carry projections through T33[4]"<<endl;
}

void run(const Computation& c){
    MatrixTest m{c};
    auto sum=[](Row x,const Row& y){plus_in(x,y);return x;};
    int a=T(18,2),b=T(19,8),u=T(22,1),v=T(23,2);
    List I{a,b,u,v},O;
    ac(I);append(O,197,19,27);O.push_back(Q(31,2));
    joint(I,O);
    Row H=sum(m.entry(a,Q(25,2)),m.entry(b,Q(25,2)));
    Row G=sum(m.entry(a,Q(25,1)),m.entry(b,Q(25,1)));
    for(int j:O){
        if(j==Q(31,2)){
            assert(!h(v,j));continue;
        }
        bool p=j==Q(25,2)||j==Q(26,2)||j==Q(27,1)||j==Q(27,2);
        bool q=j==Q(25,1)||j==Q(27,2);
        assert(m.entry(u,j)==(p?one:zero));
        assert(m.entry(v,j)==(q?one:zero));
        assert(sum(m.entry(a,j),m.entry(b,j))==sum(p?H:zero,q?G:zero));
    }
    List E;append(E,199,19,21);
    joint({a,b},E);
    for(int j:E){
        assert(m.entry(a,j)==(j==Y(21,8)?one:zero));
        assert(m.entry(b,j)==(j==Y(21,4)?one:zero));
    }
    direct({X(18,2)},E);
    for(int j:E)assert(m.entry(X(18,2),j)==(j==Y(21,4)||j==Y(21,16)?one:zero));
    List L;append(L,197,28,30);append(L,198,28,30);
    for(int i:L)assert(!h(i,Q(31,2)));
    auto col=[&](int i,int n,int s,int k,Id mask){
        List J;append(J,n,s,k);direct({i},J);
        for(int j:J){
            bool t=P.cells[j].s==k && (mask>>P.cells[j].i&1);
            assert(m.entry(i,j)==(t?one:zero));
        }
    };
    for(int i:{T(26,2),T(27,4),T(25,8)})assert(!h(i,Q(31,2)));
    col(T(26,2),197,27,28,2);
    col(T(27,4),197,28,29,8);
    col(T(25,8),197,26,30,2);
    List R;
    auto row=[&](int j,List A){
        joint(R,{j});
        for(int i:R)assert(m.entry(i,j)==(find(A.begin(),A.end(),i)!=A.end()?one:zero));
    };
    append(R,197,28,30);
    row(D(31,2),{Q(28,1)});row(D(30,8),{Q(28,4)});
    R.clear();append(R,197,29,31);
    row(D(31,8),{Q(29,2)});row(D(31,16),{Q(29,4)});
    R={Q(29,1),Q(29,8)};append(R,197,30,33);
    row(D(32,16),{Q(30,8),Q(30,16)});
    row(D(33,16),{Q(29,1),Q(29,8),Q(30,16)});
    for(int i:{Q(30,8),Q(30,16)})R.erase(find(R.begin(),R.end(),i));
    row(D(34,64),{Q(29,1),Q(30,4)});
    List B;append(B,198,30,32);
    for(int i:{1,4,8})B.push_back(T(33,i));
    joint(R,B);
    for(int i:R)for(int j:B){
        bool z=((i==Q(29,1)||i==Q(29,8))&&j==T(31,16))
            ||((i==Q(29,1)||i==Q(30,2))&&j==T(32,8))
            ||((i==Q(29,1)||i==Q(30,4))&&j==T(32,16))
            ||(i==Q(31,2)&&j==T(33,4));
        assert(m.entry(i,j)==(z?one:zero));
    }
    col(Y(30,1),198,31,33,2);
    col(Y(31,4),198,32,33,112);
    R.clear();append(R,198,33,34);
    row(Q(35,8),{T(33,4),T(33,16),T(33,32)});
    R={T(33,64)};append(R,198,34,35);
    row(Q(36,32),{T(33,64)});
    R.clear();append(R,199,28,32);
    row(T(33,4),{});
    cout<<"PASS t from 18, the product on the connecting class, and the T33 test"<<endl;
}
}
void check(const Computation& c){eq31::run(c);eq31::more(c);eq31::late(c);}
