#pragma once
// Test the obstruction in the last coordinate, with simultaneous corrections.
int at(int n,int s,Id b) {
    assert(has_single_bit(b));
    return P.index(n,s,countr_zero(b));
}
int X(int s,Id b) {return at(200,s,b);}
int Y(int s,Id b) {return at(199,s,b);}
int T(int s,Id b) {return at(198,s,b);}
Id unit(int x) {return 1u<<P.cells[x].i;}

void zero_test(const Computation& c, int start, const vector<int>& out) {
    int n=P.cells[out.back()].n+1, end=P.cells[out.back()].s;
    assert(end-start <= max_gap);
    for (int y:out) {
        assert(P.cells[y].n==n-1 && (y==out.back() || P.cells[y].s<end));
        for (int z:out) assert(!order.height[y][z]);
    }
    vector<int> in;
    for (int s=start; s<end; ++s) for (int x:P.group[n][s]) {
        bool used=false;
        for (int y:out) if (order.height[x][y]) {
            assert(order.height[x][y]==1);
            used=true;
        }
        if (used) in.push_back(x);
    }
    for (int x:in) for (int z:in) assert(!order.height[x][z]);
    assert(in.size()<=14);
    for (Id m=0; m<(1u<<in.size()); ++m) {
        for (int y:out) {
            Row r;
            bits(m,[&](int i) {
                if (order.height[in[i]][y]) plus_in(r,c.scalar(in[i],y));
            });
            if (y==out.back()) {
                if (!r.empty()) cerr<<"Test unresolved "<<n<<" "<<end<<" "<<unit(y)
                                    <<" assignment "<<m<<" terms "<<r.size()<<endl;
                assert(r.empty());
            } else if (r==Row{0}) break;
        }
    }
}

// Lifts supported in the upward closure of a single input. All obstructions
// before the last grade are absent. At the last grade read the direct rows.
void image(const Computation& c, int x, int end, Id expect, Id omit=0) {
    int n=P.cells[x].n-1;
    assert(end-P.cells[x].s<=max_gap && expect<(1u<<P.group[n][end].size()));
    for (int s=P.cells[x].s+1; s<=end; ++s) for (int y:P.group[n][s]) {
        if (s<end) {
            if(order.height[x][y]) cerr<<"Unexpected height "<<P.cells[x].s<<" ["<<unit(x)<<"] -> "<<s<<" ["<<unit(y)<<"] height "<<int(order.height[x][y])<<endl;
            assert(!order.height[x][y]);
        }
        else {
            assert(order.height[x][y]<=1);
            if (unit(y)&omit) continue;
            auto r=c.scalar(x,y);
            if(r!=(unit(y)&expect ? Row{0}:Row{})) cerr<<"Unknown image "<<P.cells[x].s<<" ["<<unit(x)<<"] -> "<<s<<" ["<<unit(y)<<"] terms "<<r.size()<<endl;
            assert(r==(unit(y)&expect ? Row{0}:Row{}));
        }
    }
}
