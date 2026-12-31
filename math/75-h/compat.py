"""Test joint Moore inputs on the five bottom symbols and three earlier pinches."""
from pathlib import Path
import runpy

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
base = runpy.run_path(str(here/'a28T14.py'))
driver = base['driver']
original = driver['run']
change = base['chi']['change']

def inputs():
    old=base['inputs']()
    move=(186,14,1,3)
    new=change(*old,move)
    assert change(*new,move)==old
    assert sum(len(r) for _,_,_,r in new[0])==71768
    def product(n,s,b):
        out=0
        for m,t,i,r in new[0]:
            if (m,t)==(n+7,s+1):
                for d,j,v in r:
                    if d==8 and b>>j&1 and v&1:
                        out ^= 1<<i
        return out
    assert product(186,11,1)==1 and product(193,12,1)==4
    return new

def replay(path,header,**kwargs):
    assert source==path.parent
    original.__globals__['source']=source
    # In the new basis the former output 3 is unit 1.
    stage=kwargs['stage_equations']
    old=here.parent/'69-incoming/stage.hpp'
    a=old.read_text()
    test='assert(get(x,y)==(i==0?a:one));'
    assert a.count(test)==1
    a=a.replace(test,'assert(get(x,y)==(y==unit(186,14,2)?Row{}:(i==0?a:one)));')
    a=a.replace('../67-chi/refine.hpp',str(here.parent/'67-chi/refine.hpp'))
    st=stage.read_text()
    label='#include "'+str(old)+'"'
    assert st.count(label)==1
    stage.write_text(st.replace(label,a))
    original(path,here/'compat.hpp',**kwargs)

if __name__=='__main__':
    driver['run']=replay
    base['main'].__globals__['inputs']=inputs
    base['main']()
