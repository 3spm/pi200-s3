#include "../66-hidden19/sigma_common.hpp"
#include "c20double.hpp"
void check(const Computation& c){
    c20double(c);
    using namespace sigma;
    MatrixTest t{c};
    auto T=[](int s,int i=1){return cell(195,s,i);};
    auto U=[](int s,int i=1){return cell(196,s,i);};
    auto V=[](int s,int i=1){return cell(197,s,i);};
    int x=U(25,2),y=U(26,4),z=U(27,2),w=U(28);
    List I{x,y,z,w},J{U(28,16),U(29,4),U(29,8),U(30),U(31),U(31,2)};
    ac(I);ac(J);
    Row a=t.entry(x,T(29,32));
    auto has=[](const List& v,int j){return find(v.begin(),v.end(),j)!=v.end();};
    auto line=[&](List v,int k,List unit,List same=List{},List free=List{}){
        for(int i:v){
            if(has(free,i))continue;
            assert(h(i,k)<=1);
            assert(t.entry(i,k)==(has(unit,i)?one:has(same,i)?a:zero));
        }
    };
    List pre;
    append(pre,195,26,30);
    direct(I,pre);
    for(int k:pre){
        if(k==T(29,16))line(I,k,{x,y});
        else if(k==T(29,32)||k==T(30,8))line(I,k,{z},{x});
        else if(k==T(30,2))line(I,k,{x,w});
        else line(I,k,{});
    }
    for(int k:{T(31),T(31,8),T(32),T(32,2),T(32,8),T(33),T(33,2)}){
        direct(I,{k});
        if(k==T(31,8)){line(I,k,{z},{x});continue;}
        Row r;
        for(int i:I)plus_in(r,t.entry(i,k));
        assert(r.empty() && t.entry(z,k).empty());
    }
    auto short_cols=[&](int i,int end,vector<int> last){
        List v;append(v,196,P.cells[i].s+1,end);
        direct({i},v);
        for(int k:v)line({i},k,has(last,k)?List{i}:List{});
    };
    for(int i:J){
        List v;append(v,195,P.cells[i].s+1,33);
        direct({i},v);
        for(int k:v){
            if(P.cells[i].s<31&&(k==T(33,8)||k==T(33,16)))continue;
            bool b=(i==U(28,16)&&(k==T(31,2)||k==T(31,4)||k==T(33,4)||k==T(33,8)))||
                   (i==U(29,4)&&k==T(31,2))||(i==U(29,8)&&k==T(31,4))||
                   (i==U(30)&&k==T(32,4))||(i==U(31)&&k==T(33,8))||
                   (i==U(31,2)&&k==T(33,16));
            assert(t.entry(i,k)==(b?one:zero));
        }
    }
    cout<<"PASS prescription and corrections through 33"<<endl;
    // Moore extension of this particular lift
    List src=I;
    for(int i:J)src.push_back(i);
    for(int i:{V(25),V(26,8),V(27),V(27,16),V(29)})src.push_back(i);
    List tests;
    append(tests,196,26,31);
    tests.push_back(U(32));
    for(int k:tests){
        if(k==U(29,16)||k==U(31,8)||k==U(31,4))continue;
        for(int i:src)if(h(i,k))
            for(int j:src)assert(!h(j,i));
        if(k==U(28,2))line(src,k,{x,V(25)});
        else if(k==U(29,4))line(src,k,{z},{x});
        else if(k==U(30))line(src,k,{x,w});
        else if(k==U(31,2)){
            line(src,k,{z,w},{},{x,y});
            Row r=t.entry(x,k);plus_in(r,t.entry(y,k));plus_in(r,a);assert(r==one);
        }
        else if(k==U(30,2)||k==U(32))line(src,k,{U(29,8),V(26,8)},{},{V(25)});
        else line(src,k,{});
    }
    ac({U(30,2),U(32)});
    assert(t.entry(V(25),U(30,2))==t.entry(V(25),U(32)));
    short_cols(V(27),31,{U(29,16)});
    short_cols(V(27,16),31,{U(31,8)});
    short_cols(V(29),31,{U(31,4)});
    cout<<"PASS top corrections through 31, bit 1 at 32"<<endl;
    List inputs;append(inputs,196,32,35);
    List outputs{T(35,4),T(36),T(36,16)};
    direct(inputs,outputs);
    for(int k:outputs)for(int i:inputs)if(h(i,k))
        for(int j:inputs)assert(!h(j,i));
    line(inputs,T(35,4),{U(32),U(33),U(33,4)});
    line(inputs,T(36),{U(32),U(33)},{},{U(32,4)});
    line(inputs,T(36,16),{U(32),U(33,4)});
    for(int i:P.group[196][32])for(int k:P.group[195][36])if(k!=T(36,4)){
        assert(h(i,k)<=1);
        if(i!=U(32)&&!(i==U(32,4)&&k==T(36)))assert(t.entry(i,k).empty());
    }
    t.column(U(34),195,36,4);
    for(int i:P.group[196][32]){
        t.column(i,195,34,0);t.column(i,195,35,i==U(32)?4:0);
    }
    for(int i:P.group[196][33])t.column(i,195,35,i==U(33)||i==U(33,4)?4:0);
    for(int i:P.group[195][34]){
        t.column(i,195,35,0);t.column(i,195,36,i==T(34)?4:16);
    }
    for(int i:P.group[195][35])t.column(i,195,36,0);
    assert(P.group[195][34].size()==2);
    List b;append(b,196,29,32);direct({V(28,2)},b);
    for(int k:b)if(k!=U(32,16))line({V(28,2)},k,k==U(32,8)?List{V(28,2)}:List{});
    short_cols(V(30,4),32,{U(32,16)});
    List v;append(v,196,28,32);direct({V(27,2)},v);
    for(int k:v)if(k!=U(32,4))line({V(27,2)},k,k==U(32,2)?List{V(27,2)}:List{});
    cout<<"PASS joint obstruction, three connecting images"<<endl;
    Row k=t.entry(V(27,2),U(32,4));
    for(int j=0;j<10;j++){
        int n=167+5*j,s=21+j;
        int i=cell(n,s,(j==0||j==6)?2:1);
        int target=vector<int>{1,9,2,1,1,17,2,1,4,2}[j];
        int aux=vector<int>{2,2,4,2,2,2,4,2,8,4}[j];
        List all;append(all,n-1,s+1,s+5);
        direct({i},all);
        for(int out:all){
            int bit=1<<P.cells[out].i;
            if(P.cells[out].s<s+5)assert(!h(i,out));
            else{
                assert(t.entry(i,out)==((bit&target)?one:bit==aux?k:zero));
                if((j<4||j==6)&&bit==(target&-target)){
                    List later;append(later,n,s+1,s+4);
                    for(int t:later)assert(!h(t,out));
                }
            }
        }
        assert((target|aux)>>P.group[n-1][s+5].size()==0);
    }
    cout<<"PASS ten linked columns and five nonzero fifth differentials"<<endl;
}
