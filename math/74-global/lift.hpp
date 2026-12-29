// Scalar and positive-degree projections for the Moore-source lift.
#include "../66-hidden19/sigma_common.hpp"
namespace first_restriction {
#include "../74-theory/b14.hpp"
}
void check(const Computation& c) {
    using namespace sigma;
    MatrixTest m{c};
    auto bit=[](int x){return Id(1)<<P.cells[x].i;};
    auto range=[](int n,int a,int b){List v;append(v,n,a,b);return v;};
    auto at=[&](int x,int y,int k=0) {
        assert(h(x,y)<=1);
        return m.entry(x,y,k);
    };
    if(first_grade==9){
        int y=cell(199,12,1), t=cell(198,14,16);
        int a=cell(200,13,32), b=cell(200,15,64);
        ac({t,y}); ac({a,b});
        for(int s=13;s<=16;s++){
            m.column(y,198,s,s==16?1152:0);
            if(s<=15)m.column(y,200,s,s==13?32:0);
            if(s>14){
                m.column(t,197,s,0);
                m.column(t,198,s,s==16?1024:0);
                m.column(t,199,s,s==16?64:0);
            }
            for(int q:P.group[200][s]){
                if(s>13 && s<=15)assert(!h(a,q));
                if(s==15){
                    assert(at(t,q)==zero);
                    assert(at(t,q,1)==(q==b?one:zero));
                }
            }
        }
        // The second coordinate of the connecting lift and two
        // successive eta products on the specified two-layer lifts.
        assert(!h(y,cell(198,17,16)));
        for(int mask:{128,1024}){
            int v=cell(198,16,mask);
            m.column(v,199,17,mask==128?0:8);
            for(int k:{2,4,64})assert(at(v,cell(199,18,k))==zero);
        }
        assert(at(cell(199,17,8),cell(200,19,4))==zero);
        assert(P.group[200][16].size()==4);
        List obstruction=range(199,14,18);
        direct({a,b},obstruction);
        for(int x:{a,b})for(int u:obstruction){
            bool hit=u==cell(199,17,8) || u==cell(199,18,32);
            assert(at(x,u)==(hit?one:zero));
        }
        for(int u:range(200,14,15))assert(!h(a,u));
        cout<<"PASS ordinary coextension, bottom eta and first relative obstruction"<<endl;
    }else{
        assert(first_grade==10);
        // Use identical signed coordinates at all measured grades.
        first_restriction::check(c);
        for(int x:P.group[195][10])m.column(x,195,11,bit(x)==2?4:0);
        assert(P.group[194][14].size()==7);
        int p=cell(194,13,512);
        for(int n:{193,194,195,196})for(int q:range(n,14,15))assert(!h(p,q));
        for(int x:P.group[194][14]){
            Id b=bit(x);
            m.column(x,195,15,b==1?2:b==16?1280:b==32?292:b==64?256:0);
            if(!(b&14))continue;
            m.column(x,194,15,0);
            for(int q:P.group[196][15])
                assert(at(x,q,1)==(b==4 && bit(q)==2?one:zero));
        }
        for(int x:P.group[196][13]) {
            Id b=bit(x);
            m.column(x,195,15,b==1?105:(b&6)?104:b==8?72:0);
        }
        int test=cell(194,16,1024);
        for(int n:{194,195})for(int x:range(n,14,15))assert(!h(x,test));
        assert(!h(cell(195,13,32),test));
        List inputs;
        for(int x:range(195,12,13)){
            if(P.cells[x].s==12 && !(bit(x)&38))continue;
            if(P.cells[x].s==13 && bit(x)==64)continue;
            inputs.push_back(x);
            bool hit=P.cells[x].s==13 && (bit(x)&24);
            assert(at(x,test)==(hit?one:zero));
        }
        direct(inputs,{test});
        cout<<"PASS stable bottom test, first boundary, coextension correction and test 1024"<<endl;
    }
}
