"""Regenerate allres.cpp from the project resolution. Only the text logger changes."""
from pathlib import Path
src=Path(__file__).resolve().parents[2]/'work'/'src'/'compact.cpp'
s=src.read_text()
old='if(!w.tail)fprintf(genlog," %u/%d",gen(x),w.a);'
new='''fprintf(genlog," %u",gen(x));
            for(auto a=wd(x);a;a=W[a].tail)fprintf(genlog,"/%u",W[a].a);'''
assert s.count(old)==1
Path(__file__).with_name('allres.cpp').write_text(s.replace(old,new))
