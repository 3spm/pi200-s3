// Signed scalar and cone projections for the U(185,12) obstruction.
void check(const Computation& c){
    using V=vector<int>;
    const Row z{},o{0};
    auto bit=[](int x){return 1u<<P.cells[x].i;};
    auto u=[](int n,int s,Id k){assert(has_single_bit(k));return P.index(n,s,countr_zero(k));};
    auto H=[](int x,int y){return order.height[x][y];};
    auto cells=[](int n,int s,int t){
        V v;
        for(int j=s;j<=t;j++)for(int x:P.group[n][j])v.push_back(x);
        return v;
    };
    auto ac=[&](V v){for(int x:v)for(int y:v)assert(H(x,y)==0);};
    auto direct=[&](V a,V b){
        V s,t;
        for(int x:a)for(int y:b)if(H(x,y)){
            if(H(x,y)!=1)cerr<<"Height failure "<<P.cells[x].n<<" "<<P.cells[x].s<<" "<<bit(x)<<" --> "<<P.cells[y].n<<" "<<P.cells[y].s<<" "<<bit(y)<<endl;
            assert(H(x,y)==1);s.push_back(x);t.push_back(y);
        }
        ac(s);ac(t);
        for(int y:t)for(int x:s)assert(!H(y,x));
    };
    auto row=[&](int x,int y){
        Row out;
        if(H(x,y)){
            int d=P.degree(x,y);
            assert(H(x,y)==1 && d>=0 && d<=c.stored_width(P.gap(x,y)));
            for(auto &[k,v]:c.operation(x,y))if(k==alg.base[d])plus_in(out,c.equations.reduce(v));
        }
        return out;
    };
    auto test=[&](V src,int y,V hits){
        direct(src,{y});
        for(int x:src)if(row(x,y)!=(find(hits.begin(),hits.end(),x)==hits.end()?z:o)){
            cerr<<"Row failure "<<P.cells[x].n<<" "<<P.cells[x].s<<" "<<bit(x)<<" --> "<<P.cells[y].n<<" "<<P.cells[y].s<<" "<<bit(y)<<" row";
            for(int i:row(x,y))cerr<<" "<<i;
            cerr<<endl;
            assert(false);
        }
    };
    auto exact=[&](int x,int t,int mask){
        auto v=P.cells[x];
        V d=cells(v.n-1,v.s+1,t);
        direct({x},d);
        assert(mask>>P.group[v.n-1][t].size()==0);
        for(int y:d)assert(row(x,y)==((P.cells[y].s==t && (bit(y)&mask))?o:z));
    };
    auto W=[&](int s,int k){return u(182,s,k);};
    auto B=[&](int s,int k){return u(183,s,k);};
    auto J=[&](int s,int k){return u(184,s,k);};
    auto L=[&](int s,int k){return u(185,s,k);};
    if(first_grade==7){
        V a=cells(180,14,17);
        erase(a,u(180,14,1));erase(a,u(180,14,2));
        test(a,u(179,17,4),{u(180,14,4)});
        erase(a,u(180,14,4));
        test(a,u(179,18,16),{});
        cout<<"PASS stable obstruction misses S(179,18)[16]"<<endl;
        return;
    }
    if(first_grade==9){
        V src=cells(184,13,16);
        erase(src,J(13,1));erase(src,J(13,4));
        test(src,B(17,128),{J(14,2)});
        erase(src,J(14,2));
        test(src,J(15,8),{});
        V aux=cells(185,12,14);
        test(aux,J(15,8),{L(12,1)});
        cout<<"PASS R of the two Moore sources with bottom from 13"<<endl;
        return;
    }
    if(first_grade==15){
        exact(L(17,4),19,18);exact(L(17,16),19,22);
        assert(P.group[184][19].size()==5);
        test(cells(184,19,20),B(21,16),{J(19,1)});
        V j=cells(184,19,21);erase(j,J(19,1));
        test(j,B(22,16),{J(19,2),J(19,16)});
        cout<<"PASS J19 obstruction plane"<<endl;
        V tgt=cells(184,16,20);
        int a=L(15,1),b=L(17,16);
        ac({a,b});direct({a,b},tgt);
        Row p=row(a,J(19,2));
        for(int y:tgt){
            Row r=row(a,y);
            if(row(b,y)==o)plus_in(r,p);else assert(row(b,y)==z);
            assert(r==(y==J(20,8)?o:z));
        }
        int f=L(16,8),g=L(16,16);
        ac({f,g});direct({f,g},tgt);
        for(int y:tgt){
            Row r=row(f,y);plus_in(r,row(g,y));
            assert(r==(y==J(20,4)?o:z));
        }
        exact(L(17,8),21,6);exact(L(18,16),21,4);
        cout<<"PASS incoming J20 and J21"<<endl;
        exact(L(20,1),22,7);
        for(int k:{2,4,8}){
            int x=L(19,k);
            V d=cells(184,20,22);direct({x},d);
            Row v=row(x,J(22,2));
            for(int y:d){
                Id m=P.cells[y].s==22?bit(y):0;
                Row r=row(x,y);
                if(m&7)plus_in(r,v);
                if(k==8 && m==8)continue;
                assert(r==((m&(k==2?25:k==4?8:20))?o:z));
            }
        }
        cout<<"PASS J22 modulo the line 1"<<endl;
        return;
    }
    assert(first_grade==20);
    assert(P.group[184][20].size()==4 && P.group[184][21].size()==3);
    test(cells(184,20,23),B(23,8),{J(20,2)});
    V j=cells(184,20,23);erase(j,J(20,2));
    test(j,B(24,1),{J(20,1)});
    test(cells(184,21,25),B(26,2),{J(21,1)});
    cout<<"PASS J20 and J21 upper bounds"<<endl;
    V s=cells(184,22,24);
    V t{J(24,16),J(25,16),B(26,1)};
    auto a=cells(185,22,24);
    auto v=cells(183,23,24);
    direct(s,t);direct(a,t);direct(v,t);
    test(s,t[0],{J(23,2)});
    test(s,t[1],{J(22,1),J(22,2),J(22,16)});
    test(s,t[2],{J(22,1),J(22,2),J(22,16),J(23,2)});
    for(int i:{0,1})test(a,t[i],{L(22,2)});
    test(v,t[0],{B(23,1),B(23,8)});
    test(v,t[1],{B(24,2)});
    cout<<"PASS the double and eta tests at J24,J25"<<endl;
    erase(v,B(23,1));
    test(v,W(25,2),{B(23,2)});
    erase(v,B(23,2));
    test(v,W(26,2),{B(23,4)});
    assert(P.group[183][23].size()==4 && P.group[183][24].size()==3);
    for(int k:{1,2}){
        int x=J(20,k);
        V out=cells(183,21,24);
        direct({x},out);
        for(int y:out)if(y!=B(24,4))
            assert(row(x,y)==((y==B(24,k)||(k==2&&y==B(23,8)))?o:z));
    }
    cout<<"PASS V23,V24 reduction to V24[4]"<<endl;
    exact(W(23,2),27,4);
    exact(J(25,2),28,8);
    test(cells(183,25,27),W(28,1),{B(25,1)});
    cout<<"PASS eta input and the Moore adjustment at 28"<<endl;
    V q=cells(197,25,27);
    test(q,u(196,28,2),{u(197,26,1)});
    erase(q,u(197,26,1));
    auto y=cells(198,26,27);
    y.push_back(u(198,28,4));y.push_back(u(198,28,8));
    direct(q,y);
    for(int i:q)for(int k:y)assert(row(i,k)==z);
    cout<<"PASS final eta product through 27 and both tests at 28"<<endl;
    exact(J(21,1),26,3);exact(J(23,2),26,1);
    assert(P.group[183][26].size()==3);
    int l=B(26,4);
    V d=cells(198,27,27);
    d.push_back(u(198,28,4));d.push_back(u(198,28,8));
    for(int k:{182,183})for(int i:cells(k,27,28))d.push_back(i);
    direct({l},d);
    for(int i:d)assert(row(l,i)==(i==B(28,8)?o:z));
    cout<<"PASS bottom at 26 on the cone of alpha"<<endl;
    V top=cells(184,22,25);
    erase(top,J(22,2));
    assert(P.group[191][24].empty());
    V pairs{u(191,25,2),u(191,26,1)};
    direct(top,pairs);
    for(int i:top)for(int k:pairs)assert(row(i,k)==z);
    auto incoming=[&](int x,int mask){
        V b=cells(191,P.cells[x].s+1,25);
        b.push_back(u(191,26,1));
        direct({x},b);
        for(int i:b)assert(row(x,i)==(P.cells[i].s==25&&(bit(i)&mask)?o:z));
    };
    incoming(u(192,23,1),9);
    incoming(u(192,22,1),4);
    incoming(u(192,21,8),8);
    V masks=cells(191,27,27);
    masks.push_back(u(191,26,2));
    V finalrows=cells(198,27,27);
    finalrows.push_back(u(198,28,4));finalrows.push_back(u(198,28,8));
    direct(masks,finalrows);
    for(int i:masks)for(int k:finalrows)assert(row(i,k)==z);
    cout<<"PASS pinched terms on both sigma cones"<<endl;
}
