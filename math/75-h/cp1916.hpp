// Include after h30r26.hpp.
namespace cp1916 {
void run(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    int a=cell(189,18,4),b=cell(191,18,1);
    int act[202][16]={};
    for(int n=186;n<=201;++n)for(int d=0;d<=201-n;++d){
        int k=0;
        for(int t4=0;15*t4<=d;++t4)for(int r=0;15*t4+7*r<=d;++r)for(int q=0;15*t4+7*r+3*q<=d;++q){
            int p=d-15*t4-7*r-3*q, s=p+q+r+t4;
            if(s==(p|q|r|t4)&&((n-185)&s)==s)act[n][d]|=1<<k;
            ++k;
        }
        assert(k==alg.count[d]);
    }
    auto eval=[&](int u,int y){
        Row r;
        int n=P.cells[u].n,d=P.degree(u,y);
        if(d<0)return r;
        assert(d<=15);
        for(int k=0;k<alg.count[d];++k)
            if((act[n][d]>>k)&1)plus_in(r,t.entry(u,y,k));
        return r;
    };

    for(int n=188;n<=200;n+=2)for(int y:P.group[n][19]){
        assert(eval(a,y)==((y==cell(192,19,32)||y==cell(200,19,16))?one:zero));
        assert(eval(b,y)==(y==cell(192,19,32)?one:zero));
    }
    cout<<"PASS initial cancellation and attaching symbol"<<endl;
    int j=cell(196,20,1), l=cell(196,20,2), r=cell(196,20,4);
    int m=cell(194,19,1);
    for(int n=188;n<=198;n+=2)for(int y:P.group[n][20]){
        assert(eval(cell(195,19,2),y)==(y==l?one:zero));
        assert(eval(cell(195,19,8),y)==(y==r?one:zero));
        if(y==l||y==r)continue;
        for(int u:{a,b})if(h(u,y)){
            if(y==j&&u==a){
                assert(h(u,y)==2);
                assert(h(u,m)&&h(m,y));
                assert(eval(u,m)==zero);
                for(int z=0;z<int(P.cells.size());++z)
                    if(h(u,z)&&h(z,y))assert(z==m);
            }else assert(h(u,y)==1&&eval(u,y)==zero);
        }
    }
    cout<<"PASS corrections through 20"<<endl;
    int v=cell(198,21,1),w=cell(193,19,8);
    List I{a,b,cell(195,19,2),cell(195,19,8)};
    for(int n=188;n<=198;n+=2)for(int y:P.group[n][21]){
        if(n==192 || n==196 || (n==194 && y!=cell(194,21,1)) || (n==198 && y!=v))continue;
        for(int u:I)if(h(u,y)){
            if(y==v&&u==a){
                assert(h(u,y)==2);
                assert(h(u,w)&&h(w,y));
                for(int z=0;z<int(P.cells.size());++z)
                    if(h(u,z)&&h(z,y))assert(z==w);
                assert(t.entry(w,y)==zero && t.entry(w,y,2)==zero);
            }else assert(h(u,y)==1&&eval(u,y)==zero);
        }
    }

    cout<<"PASS CP projection through 21"<<endl;
    auto rp=[&](int n,int i,List corrections){
        for(int k=188;k<=199;++k)for(int y:P.group[k][21]){
            Row q;
            for(int u:corrections)plus_in(q,eval(u,y));
            assert(q==(y==cell(n,21,i)?one:zero));
        }
    };
    auto c20=[](int n,int i){return cell(n,20,i);};
    rp(192,1,{c20(190,1)});
    rp(192,2,{c20(190,16)});
    rp(192,4,{c20(190,2),c20(190,16)});
    rp(192,8,{c20(191,2)});
    rp(192,16,{c20(190,8),c20(191,2),c20(191,4)});
    rp(194,2,{c20(192,8)});
    rp(194,4,{c20(190,2),c20(190,4)});
    rp(196,1,{c20(191,1)});
    rp(196,2,{c20(191,4),c20(192,8)});
    rp(198,2,{c20(192,2)});
    rp(198,4,{c20(192,4)});
    cout<<"PASS RP corrections"<<endl;
    // Literal two-layer lifts with the four independent corrections at 20.
    assert(P.group[200][20].size()==4);
    auto correct=[&](int n,int m,int mask,bool extra){
        int u=cell(n,19,m);
        int change=cell(192,20,4);
        if(extra)assert(!h(u,change));
        for(int k=185;k<=200;++k)for(int y:P.group[k][20])
            assert(eval(u,y)==((k==200 && (mask>>P.cells[y].i&1))?one:zero));
        for(int k=185;k<=199;++k)for(int y:P.group[k][21]){
            assert(h(u,y)<=1);
            Row v=eval(u,y);
            if(extra)plus_in(v,eval(change,y));
            assert(v.empty());
        }
    };
    correct(191,2,1,false);
    correct(192,4,11,false);
    correct(199,1,12,false);
    correct(199,16,8,true);
    cout<<"PASS four corrections through 21"<<endl;

    // The obstruction including the new cell is an ordinary binary matrix.
    // Keep that part last in each column, after the internal obstruction.
    for(int s=18;s<=34;++s){
        vector<Row> piv(P.cells.size());
        for(int n=186;n<=200;++n)for(int x:P.group[n][s]){
            Row col;
            for(int k=185;k<=200;++k)for(int y:P.group[k][s+1]){
                Row v=eval(x,y);
                assert(v==one || v==zero);
                if(v==one)col.push_back(y);
            }
            sort(col.begin(),col.end());
            while(!col.empty()){
                int i=col.front();
                if(piv[i].empty()){piv[i]=col;break;}
                plus_in(col,piv[i]);
            }
        }
        for(int y:P.group[200][s+1]){
            Row col{Id(y)};
            while(!col.empty()){
                int i=col.front();
                assert(!piv[i].empty());
                plus_in(col,piv[i]);
            }
        }
    }
    cout<<"PASS all primary projections from 19 to 35"<<endl;
}
}
