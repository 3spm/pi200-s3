#define check check_b14
#include "../74-theory/b14.hpp"
#undef check
#include "../66-hidden19/sigma_common.hpp"
void check(const Computation& c){
    check_b14(c);
    using namespace sigma;
    MatrixTest m{c};
    if (first_grade==8) {
        int x=cell(195,11,4);
        for(int s=12;s<=16;s++){
            m.column(x,194,s,0);
            if(s<=15)m.column(x,196,s,0);
        }
        assert(P.group[195][10].size()==3);
        for(int z:P.group[195][10])
            m.column(z,194,12,vector<int>{8,16,0}.at(P.cells[z].i));
        assert(P.group[194][12].size()==5);
        for(int z:P.group[194][12])
            m.column(z,194,13,vector<int>{0,0,0,16,32}.at(P.cells[z].i));
        cout<<"PASS zero eta lift, incoming and primary double at S194.12"<<endl;
    } else if(first_grade==10) {
        int y=cell(194,16,2), w=cell(194,16,1024);
        int r=cell(195,13,8), t=cell(195,13,16);
        List I,J;
        append(I,195,12,15);
        for(int z:I){
            int s=P.cells[z].s, bit=1<<P.cells[z].i;
            if((s==12 && (bit&25)) || (s==13 && bit==64))continue;
            J.push_back(z);
        }
        direct(J,{y,w});
        for(int z:J){
            assert(m.entry(z,y)==(z==r?one:zero));
            if(z!=r)assert(m.entry(z,w)==(z==t?one:zero));
        }
        cout<<"PASS M194.16[2,1024] exclude M195.13[8,16]"<<endl;
    }
}
