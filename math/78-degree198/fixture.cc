#include <vector>
#include <iostream>
#include <algorithm>
#include <sstream>
#include <fstream>
#include <map>
#include <cassert>
#include <bit>
using namespace std;
using Id=unsigned long long;
using Row=vector<Id>;
void plus_in(Row& a,const Row& b){Row c;set_symmetric_difference(a.begin(),a.end(),b.begin(),b.end(),back_inserter(c));swap(a,c);}
struct Cell {int n,s,i;};
struct Cells {
    map<int,Cell> cells;
    map<int,map<int,vector<int>>> group;
    int index(int n,int s,int i){for(int j:group[n][s])if(cells[j].i==i)return j;assert(false);return -1;}
    int degree(int x,int y){return cells[y].n-cells[x].n+1;}
    int gap(int x,int y){return cells[y].s-cells[x].s;}
} P;
struct Order {map<int,map<int,int>> height;} order;
struct Alg {int base[32]{};int count[32]{};} alg;
constexpr int max_gap=8;
struct Computation {
    struct Eq{Row reduce(const Row& a) const{return a;}}equations;
    map<pair<int,int>,map<int,Row>> rows;
    auto operation(int x,int y)const{auto it=rows.find({x,y});return it==rows.end()?map<int,Row>{}:it->second;}
    int stored_width(int g) const{return 7;}
};
#include "sigma_common.hpp"
#include "core.hpp"
int main(int argc,char** argv){
    assert(argc==2);ifstream file(argv[1]);string line;Computation c;
    fill_n(alg.count,32,1);
    while(getline(file,line)){
        istringstream row(line);char op;int x,y,k;row>>op>>x>>y>>k;
        if(op=='C'){Id m;row>>m;P.cells[x]={y,k,int(countr_zero(m))};P.group[y][k].push_back(x);}
        else if(op=='H')order.height[x][y]=k;
        else if(op=='D'){Id v;auto& a=c.rows[{x,y}][k];while(row>>v)a.push_back(v);sort(a.begin(),a.end());}
    }
    check(c);
}
