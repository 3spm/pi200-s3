// Independent lift tests in five different degrees.
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto plus=[](Row a, const Row& b){plus_in(a,b);return a;};
    auto sum=[&](const List& l,int j) {
        Row r;
        for(int i:l)plus_in(r,m.entry(i,j));
        return r;
    };
    auto joint=[](const List& I,const List& O){
        direct(I,O);
        for(int i:I)for(int j:O)if(h(i,j)){
            for(int k:I){
                assert(!h(k,i));
                if(h(j,k))for(int o:O)assert(!h(k,o));
            }
        }
    };
    auto B=[](int s,int b){return cell(188,s,b);};
    int x=cell(189,23,1),y=cell(189,24,2);
    List o; append(o,188,24,29);
    joint({x,y},o);
    Row alpha=m.entry(x,B(29,4));
    for(int i:o){
        assert(m.entry(x,i)==(i==B(29,4)?alpha:i==B(29,16)?one:zero));
        assert(m.entry(y,i)==(i==B(29,16)?one:zero));
    }
    List changes;
    append(changes,189,24,28);
    for(int i:changes)assert(!h(i,B(29,4)));
    cout<<"PASS the grade-29 test in degree 189"<<endl;

    auto U=[](int s,int b){return cell(196,s,b);};
    auto T=[](int s,int b){return cell(195,s,b);};
    List first{U(25,1),U(25,2)};
    List source=first;
    append(source,196,26,29);
    o.clear(); append(o,195,26,30);
    joint(source,o);
    for(int i:o){
        Row want;
        if(i==T(30,1))want=one;
        if(i==T(30,2))want=plus(one,alpha);
        if(i==T(30,4)||i==T(30,8))want=alpha;
        assert(sum(first,i)==want);
        assert(m.entry(U(28,1),i)==((i==T(30,1)||i==T(30,2))?one:zero));
    }
    for(int i:source)if(P.cells[i].s>=26){
        assert(m.entry(i,T(28,4))==(i==U(26,1)?one:zero));
        if(i!=U(26,1))assert(m.entry(i,T(30,4)).empty());
    }
    cout<<"PASS the fifth obstruction in degree 196"<<endl;

    auto D=[](int s,int b){return cell(187,s,b);};
    first={B(23,2),B(23,4)};
    int t=B(26,1),v=B(27,2),w=B(28,1);
    o.clear(); append(o,187,24,30);
    joint({first[0],first[1],t,v,w},o);
    for(int i:o){
        if(i!=D(29,1)&&i!=D(30,2)&&i!=D(30,4))
            assert(sum(first,i)==(i==D(30,8)?alpha:zero));
        if(i!=D(30,2)&&i!=D(30,4))
            assert(m.entry(t,i)==(i==D(29,1)?one:zero));
        assert(m.entry(v,i)==(i==D(30,4)?one:zero));
        assert(m.entry(w,i)==(i==D(30,2)?one:zero));
    }
    source=first;
    append(source,188,24,29);
    joint(source,{D(27,4),D(27,16),D(26,2),D(28,1),D(30,8)});
    for(int i:source)if(P.cells[i].s>=24){
        assert(m.entry(i,D(27,4))==(i==B(25,4)?one:zero));
        if(i!=B(25,4))
            assert(m.entry(i,D(27,16))==(i==B(24,1)?one:zero));
        if(i!=B(24,1))
            assert(m.entry(i,D(26,2))==(i==B(24,2)?one:zero));
        assert(m.entry(i,D(28,1))==(i==B(25,1)?one:zero));
        if(i!=B(24,1)&&i!=B(24,2)&&i!=B(25,1))
            assert(m.entry(i,D(30,8)).empty());
    }
    cout<<"PASS the seventh obstruction in degree 188"<<endl;

    auto A=[](int s,int b){return cell(194,s,b);};
    auto C=[](int s,int b){return cell(193,s,b);};
    first={T(23,2),T(23,4),T(24,4)};
    int change=T(25,2);
    o.clear();append(o,194,24,28);
    source=first;source.push_back(change);
    joint(source,o);
    for(int j:o){
        if(j!=A(28,4))
            assert(sum(first,j)==(j==A(28,2)?alpha:zero));
        assert(m.entry(change,j)==(j==A(28,4)?one:zero));
    }
    source={T(23,2),T(23,4)};append(source,195,24,27);
    joint(source,{A(28,2)});
    for(int i:source)if(P.cells[i].s>=24)
        assert(m.entry(i,A(28,2)).empty());
    cout<<"PASS the fifth obstruction in degree 195"<<endl;

    first={A(23,2),A(25,1),A(25,2)};
    o.clear();append(o,193,24,29);
    joint(first,o);
    for(int j:o){
        bool hit=(j==C(29,2)||j==C(29,4)||j==C(29,16));
        assert(sum(first,j)==(hit?alpha:zero));
    }
    source={A(23,2)};append(source,194,24,28);
    joint(source,{C(26,8),C(29,4)});
    for(int i:source){
        assert(m.entry(i,C(26,8))==(i==A(24,4)?one:zero));
        if(i!=A(24,4))
            assert(m.entry(i,C(29,4))==(i==A(23,2)?alpha:zero));
    }
    cout<<"PASS the sixth obstruction in degree 194"<<endl;
}
