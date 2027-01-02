// Requires sigma_common.hpp and the reusable late removals in n21_in.
void n19_in(const Computation& c){
    using namespace sigma;
    assert(max_gap>=10);
    MatrixTest m{c};
    auto A=[](int s,Id b){return cell(194,s,b);};
    auto B=[](int s,Id b){return cell(193,s,b);};
    auto N=[](int s,Id b){return cell(190,s,b);};
    auto M=[](int s,Id b){return cell(189,s,b);};
    auto L=[](int s,Id b){return cell(188,s,b);};
    auto project=[](const List& I,const List& T){
        direct(I,T);
        for(int x:I)for(int y:T)if(h(x,y))
            for(int z:I)assert(!h(z,x)&&!h(y,z));
    };

    int n=N(19,1),d=N(21,2),p=N(22,1),r=N(23,1),s=N(24,2);
    List I{n,d,p,r,s},T;
    append(T,189,20,26);
    T.push_back(M(27,2));T.push_back(M(28,1));T.push_back(M(29,2));
    ac(I);project(I,T);
    Row a=m.entry(n,M(25,4)),b=m.entry(n,M(26,1)),f=m.entry(n,M(26,16));
    Row q=m.entry(n,M(29,2));
    for(int y:T){
        bool g=y==M(25,4)||y==M(26,2)||y==M(26,4);
        assert(m.entry(n,y)==(g?a:(y==M(26,1)?b:(y==M(26,16)?f:(y==M(29,2)?q:zero)))));
        assert(m.entry(d,y)==(y==M(29,2)?one:zero));
        assert(m.entry(p,y)==(g||y==M(26,1)||y==M(26,16)?one:zero));
        assert(m.entry(r,y)==(y==M(26,1)?one:zero));
        assert(m.entry(s,y)==(y==M(26,16)?one:zero));
    }
    assert(P.group[189][27].size()==2 && P.group[189][28].size()==5);
    I.clear();append(I,189,27,29);project(I,List{L(30,1)});
    for(int x:I)assert(m.entry(x,L(30,1))==(x==M(27,1)?one:zero));
    I.clear();append(I,189,28,30);
    T={L(30,4),L(30,8),L(31,2)};project(I,T);
    for(int x:I){
        assert(m.entry(x,T[0])==(x==M(28,4)?one:zero));
        assert(m.entry(x,T[1])==(x==M(28,8)?one:zero));
        assert(m.entry(x,T[2])==(x==M(28,1)||x==M(28,2)||x==M(28,4)?one:zero));
    }
    I.clear();append(I,189,29,32);
    T={L(32,2),L(32,16),L(32,8),L(33,8)};project(I,T);
    Row mu=m.entry(M(30,4),T[3]);
    for(int x:I){
        assert(m.entry(x,T[0])==(x==M(29,1)?one:zero));
        assert(m.entry(x,T[1])==(x==M(29,8)?one:zero));
        if(x==M(29,1)||x==M(29,2)||x==M(29,4)||x==M(29,8))continue;
        bool z=x==M(30,4)||x==M(30,8);
        assert(m.entry(x,T[2])==(z?one:zero));
        assert(m.entry(x,T[3])==(z?mu:(x==M(29,16)?one:zero)));
    }

    // Two short suppliers, also used to build M29[2] in isolation.
    int u=N(26,4),v=N(27,1);
    I={d,u,v};T.clear();append(T,189,22,29);
    ac(I);project(I,T);
    Row sum;
    for(int y:T){
        if(y==M(29,8))continue;
        bool i=y==M(28,16)||y==M(29,16),j=y==M(29,4)||y==M(29,16);
        assert(m.entry(u,y)==(i?one:zero));
        assert(m.entry(v,y)==(j?one:zero));
        if(i||j)plus_in(sum,m.entry(d,y));
        else assert(m.entry(d,y)==(y==M(29,2)?one:zero));
    }
    assert(sum.empty());
    assert(!h(u,M(29,2))&&!h(v,M(29,2)));
    assert(!h(N(25,4),M(29,2)));

    // Bottom readings of the nu cone for the lifted N19 class.
    // The three height-two entries share the same (3,2) path.
    int z=cell(191,20,32),top=A(20,8);
    I={n,d,p,r,s,top};
    ac(I);
    T.clear();
    for(int t=20;t<=25;++t)for(int y:P.group[193][t])
        if(y!=B(23,1)&&y!=B(25,8))T.push_back(y);
    T.push_back(B(27,8));
    List hit;
    int alpha_source=cell(201,23,4),alpha_test=cell(200,30,1);
    assert(h(alpha_source,alpha_test)==1);
    Row alpha=m.entry(alpha_source,alpha_test),plusq=q;
    plus_in(plusq,one);
    for(int y:T){
        assert(!h(B(23,1),y)&&!h(B(25,8),y));
        bool pair=y==B(23,2)||y==B(24,1)||y==B(25,4);
        for(int x:I){
            bool two=x==n && pair;
            if(h(x,y)){
                hit.push_back(y);
                assert(h(x,y)==(two?2:1));
                for(int k:I)assert(!h(y,k));
            }
            if(two){
                assert(h(x,y)==2 && h(x,z)==1 && h(z,y)==1);
                for(int k=0;k<(int)P.cells.size();++k)if(h(x,k)&&h(k,y))assert(k==z);
                assert(P.degree(x,z)==2&&P.degree(z,y)==3);
                for(int j=0;j<alg.count[2];++j)assert(m.entry(x,z,j)==(j==0?one:zero));
                for(int j=0;j<alg.count[3];++j)assert(m.entry(z,y,j)==(j==0?one:zero));
            }
            Row w=m.entry(x,y);
            if(two)plus_in(w,one);
            Row target;
            if(x==n){
                if(y==B(22,1)||y==B(23,2))target=one;
                if(y==B(24,2))target=plusq;
                if(y==B(24,4))target=a;
                if(y==B(27,8))target=alpha;
            }
            if(x==d && y==B(24,2))target=one;
            if(x==p && y==B(24,4))target=one;
            if(x==top && (y==B(22,1)||pair))target=one;
            assert(w==target);
        }
    }
    ac(hit);
    for(int x:P.group[190][25])assert(!h(x,B(27,8)));
    for(int x:P.group[190][26])assert(!h(x,B(27,8)));
    // Joint scalar constraints after a B24[3], B25[4] change.
    auto C=[](int t,Id i){return cell(192,t,i);};
    List fixed{B(24,1),B(24,2),B(25,4),B(26,1),B(26,4),B(26,16)};
    I={B(24,1),B(24,2),B(25,4)};
    for(int x:{B(24,1),B(24,2)})for(int y:P.group[193][25])assert(!h(x,y));
    append(I,193,26,29);
    T={C(28,32),C(28,64),C(29,2),C(30,2),C(30,4),C(30,16)};
    project(I,T);
    for(int x:I){
        assert(m.entry(x,T[0])==(x==B(24,1)||x==B(26,16)?one:zero));
        assert(m.entry(x,T[1])==(x==B(24,1)||x==B(26,4)?one:zero));
        assert(m.entry(x,T[2])==(x==B(24,1)||x==B(26,1)?one:zero));
        if(find(fixed.begin(),fixed.end(),x)!=fixed.end())continue;
        assert(m.entry(x,T[3])==(x==B(27,1)?one:zero));
        assert(m.entry(x,T[4])==(x==B(27,8)||x==B(28,1)?one:zero));
        assert(m.entry(x,T[5])==(x==B(26,8)||x==B(27,16)?one:zero));
    }
    Row e4,e16;
    for(int x:fixed){plus_in(e4,m.entry(x,T[4]));plus_in(e16,m.entry(x,T[5]));}
    assert(e4.empty() && e16==alpha);
    // Identify the scalar called alpha from the obstruction of Z22[2].
    I={cell(201,22,2)};append(I,201,23,29);
    T={cell(200,26,4),cell(200,26,8),alpha_test};
    // All predecessors of the three tests are retained. Later changes
    // that are successors of a test need not be in this projection.
    List reached;
    for(int x:I)if(any_of(T.begin(),T.end(),[&](int y){return h(x,y);}))reached.push_back(x);
    ac(reached);project(reached,T);
    for(int x:I){
        assert(m.entry(x,T[0])==((x==I[0]||x==alpha_source)?one:zero));
        assert(m.entry(x,T[1])==(x==cell(201,23,16)?one:zero));
        if(x!=alpha_source && x!=cell(201,23,16))assert(m.entry(x,T[2]).empty());
    }
    cout<<"PASS N19[1] to 33, N21[2] to 28 and the residual nu rows"<<endl;
}
