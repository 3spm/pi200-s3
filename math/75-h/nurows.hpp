// Include after sigma_common.hpp.  The two stages are on a single cone lift.
namespace nurows {
using namespace sigma;
void test(const Computation& c){
    MatrixTest m{c};
    auto W=[](int s,Id i=1){return cell(202,s,i);};
    auto Z=[](int s,Id i=1){return cell(201,s,i);};
    auto G=[](int s,Id i=1){return cell(206,s,i);};
    auto L=[](int s,Id i=1){return cell(205,s,i);};
    List in;
    append(in,202,28,34);
    append(in,206,28,34);
    const List first{Z(31),L(30,16),Z(31,16),Z(32,2),Z(32,8),
                     Z(32,32),Z(32,64),L(31,128),Z(32,128),
                     Z(33,32),Z(34,16),Z(35),L(31,16)};
    const List drops{W(28),W(29),W(29,16),W(29,2),W(30,2),
                     W(30,4),W(28,4),W(29,4),W(28,2),
                     W(31,4),W(31,32),W(32),W(30)};
    const List last{L(30,8),L(32,16),L(31,256),L(33,4),Z(35,256),L(35,2)};
    // Every reached column is minimal. Only the two indicated intervals
    // have height two, one per stage. Check both full Milnor paths.
    auto project=[&](const List& T,int u,int v,int p,int q,bool raw){
        ac(T);
        for(int x:in)for(int y:T)if(h(x,y)){
            for(int i:in)assert(!h(i,x));
            for(int z:T)assert(!h(z,x));
            assert(P.degree(x,y)==0 || P.degree(x,y)==4);
            assert(h(x,y)==((x==u && y==v)?2:1));
        }
        assert(h(u,v)==2 && P.degree(u,v)==4);
        assert(m.entry(u,v)==(raw?one:zero));
        int count=0;
        for(int z=0;z<(int)P.cells.size();++z)if(h(u,z)&&h(z,v)){
            ++count;
            assert(z==p || z==q);
            assert(h(u,z)==1 && h(z,v)==1);
            int d=P.degree(u,z),b=P.degree(z,v);
            assert(d==(z==p?3:2) && b+d==5);
            for(int j=0;j<alg.count[d];++j)
                assert(m.entry(u,z,j)==(j==d-2?one:zero));
            for(int j=0;j<alg.count[b];++j)
                assert(m.entry(z,v,j)==(j==b-2?one:zero));
        }
        assert(count==2);
    };
    auto entry=[&](int x,int y){
        Row a=m.entry(x,y);
        // Of the two checked paths only (3,1)|(2,0)
        // contributes to the Hopf-pair correction for nu.
        if(h(x,y)==2)plus_in(a,one);
        return a;
    };
    project(first,W(28,2),L(31,128),cell(204,29,32),cell(203,30,8),true);
    assert(first.size()==drops.size());
    for(int x:drops){
        assert(find(in.begin(),in.end(),x)!=in.end());
        for(int i:in)assert(!h(i,x));
    }
    List reduced=in;
    for(size_t j=0;j<first.size();++j){
        for(int x:reduced)assert(entry(x,first[j])==(x==drops[j]?one:zero));
        reduced.erase(find(reduced.begin(),reduced.end(),drops[j]));
    }
    in=reduced;
    project(last,W(32,4),L(35,2),cell(204,33,4),cell(203,34,32),false);
    for(int x:in){
        assert(entry(x,last[0])==(x==G(28)?one:zero));
        if(x==G(28))continue;
        assert(entry(x,last[1])==(x==G(29)?one:zero));
        if(x==G(29))continue;
        assert(entry(x,last[2])==(x==G(28,4)?one:zero));
        if(x==G(28,4))continue;
        Row a=entry(x,last[3]),b=entry(x,last[4]),d=entry(x,last[5]);
        assert(a==((x==G(30)||x==G(30,2))?one:zero));
        assert(b==(x==W(32,4)?one:zero));
        plus_in(d,a);
        assert(d==b);
    }
    cout<<"PASS two corrected nu rows, Z35[256] = L35[2]"<<endl;
}
}
