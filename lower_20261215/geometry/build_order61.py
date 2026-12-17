from pathlib import Path
import sys
sec=Path(__file__).resolve().parents[2]/'work'/'secondary'
sys.path.insert(0,str(sec))
from write import Algebra,Res,extract
m,l,h,f,g=map(int,sys.argv[1:])
assert l>=m+9 and m in (21,28) and f>=1
name=f'o{m}_{l}_{h}_{f}_{g}'
r=Res(Algebra(m),f,g,l,h)
r.unstable(sec.parent/'run')
extract(r,name+'.res')
s=(sec/'sec.cpp').read_text()
old='if(!d)info.push_back({i,z});';assert s.count(old)==1
s=s.replace(old,'if(d<=1)info.push_back({i,z});')
old='pool.push_back(new I[BLOCK]);'
s=s.replace(old,'assert(pool.size()<65);'+old)
Path('order61.cpp').write_text(s)
print(name)
