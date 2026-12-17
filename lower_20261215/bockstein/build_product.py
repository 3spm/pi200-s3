"""A compact on-demand primary product test for specific unstable source stems."""
from pathlib import Path
root=Path('../../work')
a=(root/'thirdpage/fastchoice.cpp').read_text()
b=(root/'src/products.cpp').read_text()
c=a[:a.index('// Outputs all nonzero products')]+b[b.index('void calc('):b.index('int main(int argc')]+a[a.index('int main(int argc'):]
c=c.replace('if(stem<mindeg||stem>maxdeg)continue;', 'if(stem<mindeg||stem>maxdeg||!want.count(stem)||u>=to||u+dep<from)continue;')
c=c.replace('maketable(Pmax); for(auto &row:table)V{}.swap(row);','').replace('vector<uint16_t>{}.swap(pool);','')
c=c.replace('int q;while(cin>>q)','threads=1; int q;while(cin>>q)')
assert c.count('!want.count')==1
Path('prod_low.cpp').write_text(c)
