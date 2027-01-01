// Short order test for the same signed coefficient.
namespace line186 {
using namespace sigma;
int V(int s,int b){return cell(186,s,b);}
int B(int s,int b){return cell(187,s,b);}
void run(const Computation& c){
    MatrixTest m{c};
    auto sum=[](Row a,const Row& b){plus_in(a,b);return a;};
    const Row alpha=m.entry(cell(189,23,1),cell(188,29,4));
    int x=V(26,1),g=V(28,2),t=V(28,32),p=B(20,64),q=B(21,4);
    List I,O;
    append(I,187,20,28);
    for(int i:I)assert(!h(i,x));
    append(O,185,27,28);append(O,186,27,28);direct({x},O);
    for(int j:O)assert(m.entry(x,j)==((j==g||j==V(28,4)||j==t)?one:zero));
    for(int i: P.group[186][27])for(int j: P.group[186][28])assert(!h(i,j));
    O={V(23,1),V(23,2),V(23,4),V(23,8),V(24,2),g,V(29,8)};
    direct(I,O);ac(O);
    for(int i:I)for(int j:O)if(h(i,j))for(int a:I)assert(!h(a,i));
    for(int i:I){
        if(i!=B(20,1)){
            if(i!=B(20,4)){
                assert(m.entry(i,V(23,8))==(i==B(20,8)?one:
                      (i==B(20,16)||i==B(20,32)?m.entry(B(20,16),V(23,8)):zero)));
                for(int j:{g,V(29,8)})if(i!=B(20,8)){
                    if(i==B(20,16)||i==B(20,32))assert(m.entry(i,j)==m.entry(B(20,16),j));
                    else if(i!=p&&i!=q)assert(m.entry(i,j).empty());
                }
            }
            assert(m.entry(i,V(23,1))==((i==p||i==q||i==B(20,4))?one:zero));
            assert(m.entry(i,V(23,2))==((i==p||i==q)?one:zero));
            assert(m.entry(i,V(23,4))==((i==B(20,4)||i==B(20,16)||i==B(20,32))?one:zero));
        }
        assert(m.entry(i,V(24,2))==(i==B(20,1)?one:zero));
    }
    for(int j:{g,V(29,8)})assert(sum(m.entry(p,j),m.entry(q,j))==alpha);
    cout<<"PASS all earlier sources to 186,28[2] and 186,29[8]"<<endl;
    int a=B(24,1),b=B(25,4),d=B(22,2),l=B(22,8);
    List S{p,q,a,b,d,l};ac(S);
    O.clear();append(O,186,21,28);
    for(int j:O){
        assert(m.entry(l,j)==(j==t?one:zero));
        assert(m.entry(d,j)==(j==V(28,4)?one:zero));
        if(j==t)continue;
        bool used=j==V(26,2)||j==V(26,4)||j==V(27,2);
        assert(m.entry(a,j)==(used?one:zero));
        assert(m.entry(b,j)==(j==V(27,4)?one:zero));
        if(j!=V(28,4)&&j!=V(27,4))
            assert(sum(m.entry(p,j),m.entry(q,j))==
                (used?sum(m.entry(p,V(26,2)),m.entry(q,V(26,2))):j==g?alpha:zero));
    }
    O.erase(find(O.begin(),O.end(),t));direct(S,O);
    for(int i:{d,l}){
        List all;append(all,186,23,28);
        direct({i},all);
    }
    cout<<"PASS corrected line through 27 and sole obstruction 2*alpha at 28"<<endl;
    m.column(g,193,29,22);
    cout<<"PASS product by sigma on bit 2 is 22"<<endl;
}
}
