// Include after cp1916.hpp.
namespace rp22 {
void run(const Computation& c){
    using namespace sigma;
    MatrixTest t{c};
    int act[202][22]={};
    for(int n=180;n<=200;++n)for(int d=0;d<=201-n;++d){
        int k=0;
        for(int w=0;15*w<=d;++w)for(int r=0;15*w+7*r<=d;++r)
        for(int q=0;15*w+7*r+3*q<=d;++q){
            int p=d-15*w-7*r-3*q, s=p+q+r+w;
            if(s==(p|q|r|w)&&((n-73)&s)==s)act[n][d]|=1<<k;
            if(n>=186)assert(((n-73)&s)==((n-185)&s));
            ++k;
        }
        assert(k==alg.count[d]);
    }
    auto eval=[&](int u,int y){
        Row r;
        int n=P.cells[u].n,d=P.degree(u,y);
        if(d<0)return r;
        assert(h(u,y)<=1 && n>=180 && d<=21);
        for(int k=0;k<alg.count[d];++k)
            if((act[n][d]>>k)&1)plus_in(r,t.entry(u,y,k));
        return r;
    };
    auto H=[](int n,int m){return cell(n,20,m);};
    auto X=[](int s,int m){return cell(200,s,m);};
    int a=cell(189,18,4),b=cell(191,18,1);
    List o{a,b,cell(195,19,2),cell(195,19,8),
           cell(191,19,2),cell(199,19,1),cell(199,19,16)};
    auto among=[](int y,const List& q){return find(q.begin(),q.end(),y)!=q.end();};
    for(int u:o)assert(eval(u,X(20,2)).empty());
    for(int u:P.group[200][19])for(int y:P.group[200][20])assert(!h(u,y));
    List src{X(19,16)};
    append(src,200,20,24);
    auto check=[&](int y,List expected){
        for(int u:src){
            assert(h(u,y)<=1);
            assert(t.entry(u,y)==(among(u,expected)?one:zero));
        }
    };
    check(cell(199,23,1),{X(20,2),X(21,2)});
    check(cell(199,24,4),{X(21,2),X(22,2)});
    check(cell(199,25,8),{X(22,2)});
    cout<<"PASS second bit at 20 and 21"<<endl;

    List U{cell(192,21,4),cell(194,21,4),cell(196,21,2),
           cell(198,21,2),cell(198,21,4)};
    List d{H(190,32),H(194,2),H(194,1),H(192,2),H(196,1)};
    for(int n=185;n<=199;++n)for(int y:P.group[n][21]){
        if(!among(y,U))for(int u:o){
            bool special=(u==a && y==cell(198,21,1));
            if(!special && (!(n&1)||u==o[4]||u==o[5]||u==o[6]))assert(eval(u,y).empty());
        }
        for(int i=0;i<5;++i)assert(eval(d[i],y)==((y==U[i]||(i==2&&y==U[1]))?one:zero));
    }
    // The pullback to the longer complex adds the columns at filtration 21.
    List rows;
    for(int n=179;n<=199;++n)append(rows,n,22,22);
    vector<Row> piv(P.cells.size());
    auto reduce=[&](Row r){
        while(!r.empty()&&!piv[r.back()].empty())plus_in(r,piv[r.back()]);
        return r;
    };
    for(int n=180;n<=200;++n)for(int x:P.group[n][21]){
        Row v;
        for(int y:rows){
            Row r=eval(x,y);
            assert(r==zero || r==one);
            if(!r.empty())v.push_back(y);
        }
        sort(v.begin(),v.end());
        v=reduce(v);
        if(!v.empty())piv[v.back()]=v;
    }
    auto free=[&](int y){return reduce({Id(y)}).empty();};
    List odd{cell(193,22,1),cell(195,22,2)};
    int v=cell(198,22,1);
    for(int y:rows)if(P.cells[y].n<199&&!free(y)){
        for(int w:U)assert(!h(w,y));
        for(int w:d)assert(eval(w,y).empty());
        for(int u:o){
            if((u==a || u==b)&&among(y,odd))continue;
            if(u==a&&y==v)continue;
            assert(eval(u,y).empty());
        }
    }
    assert(h(a,v)==2);
    List mid{cell(193,19,8),cell(195,19,8),cell(195,19,16)};
    for(int w=0;w<int(P.cells.size());++w)
        assert(bool(h(a,w)&&h(w,v))==among(w,mid));
    for(int w:mid){
        assert((P.degree(a,w)&1)&&eval(a,w).empty());
        for(int k=0;k<alg.count[P.degree(w,v)];++k)assert(t.entry(w,v,k)==(k==1?one:zero));
    }
    cout<<"PASS the support through 22 and three middle columns"<<endl;

    auto adjust=[&](int mask,List I){
        ac(I);
        for(int n=185;n<=200;++n)for(int y:P.group[n][21]){
            Row r;
            for(int u:I)plus_in(r,eval(u,y));
            assert(r==((n==200&&(mask>>P.cells[y].i&1))?one:zero));
        }
        Row r;
        for(int y:rows)if(P.cells[y].n!=199&&!free(y)){
            Row q;
            for(int u:I)plus_in(q,eval(u,y));
            assert(q==one||q==zero);
            if(!q.empty())r.push_back(y);
        }
        sort(r.begin(),r.end());
        assert(reduce(r).empty());
    };
    adjust(1,{H(187,64)});
    adjust(4,{H(186,2),H(187,32),H(188,16),H(190,4),H(190,32),H(191,2),H(192,8)});
    adjust(8,{H(187,2),H(187,64),H(188,2),H(188,4),H(190,8),H(191,1),H(191,2),H(191,4)});
    adjust(16,{H(188,16),H(191,2),H(192,8),H(194,2)});
    adjust(32,{H(187,64),H(188,16),H(190,2),H(190,16),H(190,32),H(191,2),H(192,8),H(194,2)});
    assert(P.group[200][21].size()==6);
    cout<<"PASS five simultaneous product corrections at 21 through 22"<<endl;
}
}
