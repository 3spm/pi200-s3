// INCLUDE_PREVIOUS_TABLE
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto set=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    if(last_grade==31){
        auto T=[](int s,Id a){return cell(198,s,a);};
        auto Y=[](int s,Id a){return cell(199,s,a);};
        List I=set(199,21,26),O{T(25,16),T(26,16),T(27,8),T(25,2)};
        direct(I,O);
        ac(O);
        for(int x:I){
            bool a=x==Y(22,1),b=x==Y(22,4);
            assert(m.entry(x,O[0])==(a||b?one:zero));
            assert(m.entry(x,O[1])==(b?one:zero));
            assert(m.entry(x,O[3])==(x==Y(21,1)||a?one:zero));
            if(!a&&!b&&x!=Y(21,1))assert(m.entry(x,O[2])==zero);
        }
        cout<<"PASS no arrival on T27 bit 8 from grade 21 or later"<<endl;
        return;
    }
    if(first_grade==11){
        int v=cell(189,16,16);
        List O=set(188,17,24);
        direct({v},O);
        for(int y:O)assert(m.entry(v,y)==zero);
        m.column(v,192,17,6);
        cout<<"PASS U(189,16)[16] through 24 with nu symbol 6"<<endl;
        int w=cell(189,18,4);
        direct({w},O);
        for(int y:O)assert(m.entry(w,y)==zero);
        m.column(w,192,19,32);
        cout<<"PASS U(189,18)[4] through 24 with nu symbol 32"<<endl;
        return;
    }
    // CHECK_PREVIOUS_TABLE
    auto lift=[&](int x,int b,Id goal){
        auto p=P.cells[x];
        List O=set(p.n-1,p.s+1,b);
        direct({x},O);
        for(int y:O)assert(m.entry(x,y)==(P.cells[y].s==b && ((goal>>P.cells[y].i)&1)?one:zero));
    };
    lift(cell(189,21,1),25,2);
    lift(cell(188,24,2),26,2);
    lift(cell(188,25,4),27,20);
    lift(cell(188,25,1),28,9);
    lift(cell(188,26,1),29,1);
    for(auto [n,s,rank]:vector<array<int,3>>{{188,25,3},{188,26,3},{187,26,3},{187,27,5}})
        assert(P.group[n][s].size()==rank);
    for(int x:P.group[188][26])m.column(x,187,28,0);
    for(int j:{2,4})m.column(cell(188,26,j),187,29,0);
    for(int x:P.group[187][27]){
        Id i=1<<P.cells[x].i;
        m.column(x,186,29,i==1?16:i==2?32:0);
    }
    cout<<"PASS bottom extends to 25 and R image to 26"<<endl;
    auto A=[](int s,Id b){return cell(191,s,b);};
    auto D=[](int s,Id b){return cell(190,s,b);};
    List bottom=set(187,27,29);
    erase(bottom,cell(187,27,1));erase(bottom,cell(187,27,2));
    List all=bottom;append(all,191,22,29);
    erase(all,A(22,1));erase(all,A(22,2));
    List tests={D(26,1),D(26,2),D(27,16),D(27,32),D(28,4),D(29,8),D(29,16),D(30,2)};
    direct(all,tests);
    for(int x:bottom)for(int y:tests){
        bool v=x==cell(187,28,4)&&(y==D(29,16)||y==D(30,2));
        assert(m.entry(x,y)==(v?one:zero));
    }
    cout<<"PASS simultaneous bottom terms add the same bit on D29 and D30"<<endl;
    List inputs={A(26,1),A(26,2)};
    append(inputs,191,27,27);
    List outputs=set(198,27,27);
    for(int i:{4,8})outputs.push_back(cell(198,28,i));
    direct(inputs,outputs);
    for(int x:inputs)for(int y:outputs){
        bool v=x==A(26,1)&&(1<<P.cells[y].i)==8;
        assert(m.entry(x,y)==(v?one:zero));
    }
    // The last bottom inputs are one layer below the terminal tests.
    for(int x:P.group[187][27])if(P.cells[x].i>=2){
        inputs.push_back(x);
        for(int y:outputs)assert(m.entry(x,y,4)==zero);
    }
    direct(inputs,outputs);
    cout<<"PASS the two occurrences at T27 and T28"<<endl;
}
