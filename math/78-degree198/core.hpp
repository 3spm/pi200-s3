// Signed checks in the unmodified adj201r window, with a new final callback.
namespace test198 {
using namespace sigma;
int Q(int s,Id b){return cell(197,s,b);}
int T(int s,Id b){return cell(198,s,b);}
int Y(int s,Id b){return cell(199,s,b);}
int X(int s,Id b){return cell(200,s,b);}
void joint(const List& inputs,const List& outputs){
    direct(inputs,outputs);
    for(int i:inputs)for(int j:outputs)if(h(i,j)){
        for(int k:inputs)assert(!h(k,i));
        for(int k:outputs)for(int l:inputs)if(h(l,k))assert(!h(k,i));
    }
}
void run(const Computation& c){
    MatrixTest m{c};
    List I{T(28,4),T(28,8),T(30,1),T(30,2),T(31,4)},O;
    auto sum=[&](int j, int n){
        Row a;
        for(int k=0;k<n;++k)plus_in(a,m.entry(I.at(k),j));
        return a;
    };
    append(O,197,29,33);
    ac(I);joint(I,O);
    for(int j:O){
        if(j!=Q(33,2)&&j!=Q(33,8)&&j!=Q(33,16))assert(sum(j,4).empty());
        assert(m.entry(I[4],j)==(j==Q(33,8)?one:zero));
    }
    cout<<"PASS prescribed lift through 32. Only 2 and 16 can remain at 33."<<endl;
    List K{Q(33,16)}, D;append(K,197,34,34);append(D,198,34,35);joint(K,D);
    for(int i:K)for(int j:D){
        bool hit=(i==Q(33,16)&&j==T(35,8))||(i==Q(34,1)&&j==T(35,32));
        assert(m.entry(i,j)==(hit?one:zero));
    }
    cout<<"PASS eta on a residual Q33[16], allowing every Q34 correction."<<endl;
    I.push_back(Y(30,4)); I.push_back(Y(30,8));
    O={T(33,4)};append(O,198,29,32);joint(I,O);
    for(int j:O){
        Row a=sum(j,4);plus_in(a,m.entry(I[5],j));plus_in(a,m.entry(I[6],j));
        assert(a==(j==T(33,4)?one:zero));
        assert(m.entry(I[4],j).empty());
    }
    cout<<"PASS Moore lift through 32 and bit 4 of the terminal double at 33."<<endl;
    I.resize(5);O.clear();append(O,199,29,32);joint(I,O);
    for(int j:O){
        assert(sum(j,4)==((j==Y(32,1)||j==Y(32,2)||j==Y(32,8))?one:zero));
        assert(m.entry(I[4],j).empty());
    }
    cout<<"PASS prescribed right eta product with Y32[11]."<<endl;
    for(int i:P.group[197][34])m.column(i,198,35,i==Q(34,1)?32:0);
    for(int s=31;s<=34;++s)for(int i:P.group[199][s])assert(!h(i,T(35,32)));
    cout<<"PASS endpoint at 35."<<endl;
}
}
void check(const Computation& c){test198::run(c);}
