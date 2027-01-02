// Ordinary coordinates of compat.py. Unit 1 of X15 is the original mask 65.
void check(const Computation& c){
    using namespace sigma;
    MatrixTest m{c};
    auto X=[](int s,Id b){return cell(200,s,b);};
    auto Z=[](int s,Id b){return cell(201,s,b);};
    auto W=[](int s,Id b){return cell(202,s,b);};
    auto projection=[&](List I, List O){
        direct(I,O);
        for(int x:I)for(int y:O)if(h(x,y))for(int t:I)assert(!h(t,x));
    };
    List I;
    append(I,200,15,17);
    append(I,201,15,17);
    projection(I,{X(17,2),X(18,8)});
    for(int x:I){
        bool a=x==X(15,4)||x==Z(15,1);
        assert(m.entry(x,X(17,2))==(a?one:zero));
        assert(m.entry(x,X(18,8))==((a||x==X(15,1))?one:zero));
    }
    I.clear();
    append(I,200,17,18);
    append(I,201,17,18);
    projection(I,{X(19,4)});
    for(int x:I){
        bool a=x==X(17,2)||x==X(17,8)||x==X(17,16)||x==X(17,32);
        assert(m.entry(x,X(19,4))==(a?one:zero));
    }
    List J;
    append(J,201,14,16);
    append(J,200,14,17);
    I={Z(13,8),W(13,2)};
    ac(I);projection(I,J);
    for(int x:I)for(int y:J){
        bool a=y==Z(15,8)||y==Z(16,8)
           || (x==Z(13,8)&&(y==X(17,4)||y==X(17,64)));
        assert(m.entry(x,y)==(a?one:zero));
    }
    for(auto [i,j,k]:{tuple{Z(15,1),X(17,2),X(17,8)},tuple{Z(14,16),X(16,4),Z(16,8)}}){
        int s=P.cells[i].s;
        J.clear();append(J,201,s+1,s+2);append(J,200,s+1,s+2);
        // Only the bottom obstruction on the final layer is used for Z15.
        if(s==15)for(int y:P.group[201][17])erase(J,y);
        projection({i},J);
        for(int y:J)assert(m.entry(i,y)==((y==j||y==k)?one:zero));
    }
    cout<<"PASS relative Moore tests at 15,17 and three connecting lifts"<<endl;
}
