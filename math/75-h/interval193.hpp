// Included after interval194.hpp. All masks use the same signed placement.
namespace interval193 {
using namespace sigma;
int W(int s,int b){return cell(192,s,b);}
int V(int s,int b){return cell(193,s,b);}
int B(int s,int b){return cell(194,s,b);}
int T(int s,int b){return cell(195,s,b);}
void run(const Computation& c){
    MatrixTest m{c};
    auto sum=[](Row a,const Row& b){plus_in(a,b);return a;};
    const Row alpha=m.entry(cell(189,23,1),cell(188,29,4));
    auto pure=[](const List& I,const List& O){
        direct(I,O);
        for(int i:I)for(int j:O)if(h(i,j))for(int t:I)assert(!h(t,i));
    };
    List I,O,H;
    append(I,193,23,29);append(O,192,23,29);append(H,194,23,29);
    const int sizes[]={2,6,4,5,5,4,5};
    for(int s=23;s<=29;s++)assert(int(P.group[193][s].size())==sizes[s-23]);
    pure(I,O);pure(H,I);
    List J=I,D=O;
    J.insert(J.end(),H.begin(),H.end());D.insert(D.end(),I.begin(),I.end());
    pure(J,D);
    for(int i:H)for(int j:O)assert(!h(i,j));
    const int k=V(23,2),a=V(24,1),b=V(24,4),r=V(24,8),d=V(24,16),t=V(24,32),
        f=V(25,1),g=V(25,2),l=V(25,4),p=V(26,1),v=V(26,4),w=V(26,16),
        u=V(27,8),z=V(28,1);
    const List active{k,a,b,r,d,t,f,g,l,p,v,w,u,z};
    ac(active);
    for(int i:I){
        bool used=false;
        for(int j:D)if(h(i,j))used=true;
        assert(used==(find(active.begin(),active.end(),i)!=active.end()));
    }
    for(int i:active)for(int j:J)assert(!h(j,i));
    Row mu=m.entry(f,W(27,2)),lambda=m.entry(v,W(29,16));
    for(int i:I)for(int j:O){
        if(j==W(28,4)){assert(m.entry(i,j)==(i==t?one:zero));continue;}
        if(i==t)continue;
        Row R;
        if(j==W(27,2)){
            if(i==a||i==b||i==l)R=one;
            if(i==f||i==g)R=mu;
        }
        if(j==W(28,8)&&(i==v||i==w))R=one;
        if((j==W(28,32)||j==W(28,64))&&(i==k||i==a||i==d||i==g))R=one;
        if((j==W(28,32)&&i==w)||(j==W(28,64)&&i==v))R=one;
        if(j==W(29,2)){
            if(i==a||i==p)R=one;
            if(i==g)R=mu;
        }
        if(j==W(29,4)){
            if(i==b||i==r)R=one;
            if(i==f)R=sum(one,mu);
            if(i==g)R=mu;
        }
        if(j==W(29,8)&&(i==r||i==f||i==g))R=one;
        if(j==W(29,16)&&(i==v||i==w))R=lambda;
        assert(m.entry(i,j)==R);
    }
    cout<<"PASS 31 degree-193 units and 14 active bottom coordinates"<<endl;
    const int a1=B(23,1),a2=B(23,2),a8=B(23,8),c4=B(24,4),b1=B(25,1),b2=B(25,2);
    for(int i:H)for(int j:I){
        if(j==V(25,8)||j==V(26,2)||j==V(26,8)){
            assert(m.entry(i,j)==(i==(j==V(26,8)?c4:a1)?one:zero));
        }
        if(i==a1||i==c4)continue;
        Row R;
        if(i==b1&&(j==V(28,8)||j==V(29,16)))R=one;
        if((i==b2||i==a8)&&(j==V(28,2)||j==V(28,8)||j==V(29,1)||
                          j==V(29,2)||j==V(29,16)))R=one;
        if(i==a2){
            if(j==V(28,2)||j==V(29,1))R=one;
            if(j==V(29,2))R=sum(one,alpha);
            if(j==V(29,4)||j==V(29,16))R=alpha;
        }
        assert(m.entry(i,j)==R);
    }
    for(int i:I)if(i!=t)for(int j:I){
        bool hit=(i==k||i==g)&&(j==V(28,8)||j==V(29,1)||j==V(29,2));
        hit|=(i==a||i==w)&&j==V(28,2);
        hit|=i==r&&j==V(25,8);
        hit|=(i==d||i==u)&&(j==V(29,2)||j==V(29,4));
        hit|=(i==v||i==w)&&j==V(28,8);
        hit|=i==z&&j==V(29,16);
        assert(m.entry(i,j)==(hit?one:zero));
    }
    cout<<"PASS all Moore and incoming columns after the compulsory zeros"<<endl;
    // Extract products from the two short subintervals.
    I.clear();O.clear();H.clear();
    append(I,193,27,30);append(O,192,27,30);append(H,194,27,29);
    pure(I,O);
    for(int i:I)for(int j:O){
        bool hit=(i==u||i==z)&&(j==W(30,4)||j==W(30,8));
        hit|=i==V(27,1)&&j==W(30,2);
        hit|=i==V(27,16)&&j==W(30,16);
        assert(m.entry(i,j)==(hit?one:zero));
    }
    pure(I,H);
    for(int i:I)for(int j:H){
        bool hit=(i==V(27,1)||i==V(27,2)||i==V(27,4))&&j==B(29,8);
        hit|=i==u&&j==B(28,2);
        hit|=i==V(27,16)&&j==B(28,4);
        hit|=i==z&&j==B(29,16);
        hit|=i==V(28,2)&&j==B(29,32);
        assert(m.entry(i,j)==(hit?one:zero));
    }
    for(int i:H)for(int j:I)if(P.cells[j].s<=29)assert(!h(i,j));
    for(int j:{B(28,2),B(29,16)})for(int i: P.group[195][27])assert(!h(i,j));
    H.clear();O.clear();append(H,194,28,30);append(O,195,28,30);
    pure(H,O);
    for(int i:H)for(int j:O){
        bool hit=i==B(28,2)&&(j==T(30,2)||j==T(30,4));
        hit|=i==B(29,16)&&j==T(30,8);
        assert(m.entry(i,j)==(hit?one:zero));
    }
    for(int i:H)for(int j:I)assert(!h(i,j));
    cout<<"PASS the degree-193 lift and both successive eta columns"<<endl;
    int goal=cell(187,27,8);
    auto read=[&](int i,int j){assert(h(i,j)==1);return m.entry(i,j);};
    assert(read(cell(184,23,1),cell(187,30,8))==sum(one,alpha));
    assert(read(cell(185,23,1),cell(188,29,4))==alpha);
    assert(read(cell(188,20,2),goal)==alpha);
    assert(sum(read(cell(187,20,64),goal),read(cell(187,21,4),goal))==alpha);
    cout<<"PASS four further direct entries in the same coordinates"<<endl;
}
}
