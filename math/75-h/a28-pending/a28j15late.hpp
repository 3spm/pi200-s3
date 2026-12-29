    auto A=[&](int s,Id m){return at(194,s,m);};
    auto B=[&](int s,Id m){return at(195,s,m);};
    auto C=[&](int s,Id m){return at(196,s,m);};
    auto Y=[&](int s,Id m){return at(199,s,m);};
    auto table=[&](const V& i,V o,V ones,bool lift=false){
        test(i,o,lift);
        for(int y:o){
            Row r=sum(i,{y});
            if(r!=(find(ones.begin(),ones.end(),y)!=ones.end()?one:z)){
                cout<<"Unexpected "<<P.cells[i[0]].n<<"."<<P.cells[i[0]].s<<"."<<P.cells[i[0]].i<<" to "<<P.cells[y].n<<"."<<P.cells[y].s<<"."<<P.cells[y].i<<" with "<<r.size()<<" terms"<<endl;
                assert(false);
            }
        }
    };
    table({T(19,2)},rg(197,20,23),{Q(22,2),Q(23,2),Q(23,4)},true);
    table({T(20,1)},rg(197,21,23),{Q(23,2),Q(23,4),Q(23,8)},true);
    table({T(20,2)},rg(197,21,23),{Q(23,2),Q(23,4)},true);
    table({T(23,1)},rg(197,24,25),{Q(25,1),Q(25,2)},true);
    table({T(23,2)},rg(197,24,25),{Q(25,1)},true);
    auto raw=[&](int s,V o,const vector<V>& hits){
        auto i=rg(197,s,P.cells[o.back()].s-1);
        test(i,o);
        for(int j=0;j<(int)o.size();j++)for(int x:i){
            assert(val(x,o[j])==(find(hits[j].begin(),hits[j].end(),x)!=hits[j].end()?one:z));
        }
    };
    raw(23,{C(26,2)},{ld(197,23,7)});
    raw(24,{C(27,1),C(27,2)},{ld(197,24,3),ld(197,24,2)});
    raw(26,{C(28,2),C(28,4)},{ld(197,26,1),ld(197,26,2)});
    cout<<"Examined Q corrections and raw tests"<<endl;
    V a=ld(194,20,3);
    auto oa=plus(plus(rg(193,21,27),rg(195,21,23)),rg(197,21,23));
    test(plus(a,{T(19,2)}),oa,true);
    for(int y:oa){
        auto p=P.cells[y];
        if(p.n==197 && (y==Q(22,2)||p.s==23))continue;
        assert(sum(a,{y})==z);
    }
    assert(sum(a,{Q(23,1)})==one);
    cout<<"Examined nu of A and initial eta"<<endl;
    V ib=rg(195,22,26);
    V ob{A(25,4),A(25,8),A(26,2),A(26,8),A(27,1),C(25,2)};
    test(ib,ob);
    for(int x:ib){
        if(x!=B(22,1)&&x!=B(23,1)){
            assert(val(x,A(26,2))==(x==B(23,2)||x==B(23,4)?one:z));
            assert(val(x,A(26,8))==(x==B(24,8)?one:z));
            if(x!=B(24,8)){
                assert(val(x,A(27,1))==(x==B(23,4)||x==B(24,4)?one:z));
                assert(val(x,C(25,2))==(x==B(23,2)?one:z));
            }
        }
        assert(val(x,A(25,4))==(x==B(22,1)?one:z));
        assert(val(x,A(25,8))==(x==B(23,1)?one:z));
    }
    auto k=rg(197,20,23);
    test(plus(k,ib),{C(25,2)});
    for(int x:k)assert(val(x,C(25,2))==z);
    cout<<"Examined restrictions on J(A)"<<endl;
    V r=plus(plus(ld(195,22,2),ld(195,24,19)),rg(195,25,27));
    int y1=Y(21,1),y2=Y(24,1),y3=Y(24,2);
    V jo=plus(rg(198,22,27),ld(198,28,12));
    r=plus(r,{y1,y2,y3});
    test(r,jo);
    for(int x:r){
        for(int y:jo){
            if(P.cells[y].s==28||y==T(25,2)||y==T(26,4)||y==T(26,8)||y==T(27,2))continue;
            assert(val(x,y)==z);
        }
        assert(sum({x},{T(25,2),T(28,4),T(28,8)})==z);
        assert(sum({x},{T(26,4),T(26,8)})==z);
    }
    assert(val(y1,T(25,2))==one && val(y2,T(27,2))==one && val(y3,T(26,4))==one);
    assert(val(y2,T(25,2))==z && val(y2,T(26,4))==z && val(y3,T(25,2))==z);
    cout<<"Examined nu of J(A) modulo Y21 and Y24"<<endl;
    V ei{C(24,2),C(25,4),C(26,1)};
    table(ei,plus(rg(195,25,28),rg(197,25,25)),{Q(25,4)},true);
    V d=rg(197,25,27);
    V de=plus(rg(198,26,27),ld(198,28,12));
    test(d,plus(de,{C(28,2)}));
    for(int x:d){
        assert(val(x,C(28,2))==(x==Q(26,1)?one:z));
        if(x!=Q(26,1))for(int y:de)assert(val(x,y)==z);
    }
    cout<<"Examined the eta correction at Q25"<<endl;
#pragma pop_macro("assert")
    if(failures)throw runtime_error("Unresolved signed tests in provisional argument");
}
