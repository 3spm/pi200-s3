from fifthtrace import *
from itertools import product
def t3():
    t=default();z=balanced(t);z=t.system.extend(z|1<<2562)
    key=('M',198,26)
    for v in [7068,11398,11399,11401,11402]:
        assert not z>>v&1 and v not in t.system.pivots
    return t,z
def force(a,ex=False):
    for n,s,x,y in [(200,27,2,32),(200,27,64,80),(201,29,8,8)]:
        a.force(('U',n,s),x,y)
def conditions(t,z,tt,show=False):
    e=t.evaluate(z)
    count,fails=t.square(e)
    if fails:return ['d3square',fails]
    tt.space.cache_clear()
    tt.primary.cache_clear()
    tt.data[3]=e
    a=Trace(tt,endpoint=True)
    a.edges()
    try:force(a)
    except ValueError:return ['d4force']
    p=a.a.extend()
    h=a.evaluate(p)
    bad={}
    for (K,n,s),d in h.items():
        if (K,n-1,s+4) in h:
            v=compose(h[K,n-1,s+4],d)
            if any(v):bad[K,n,s]=v
    return ['d4square',bad]if bad else ['success',h,z,p,a]
if __name__=='__main__':
    t,z=t3();tt=Sequence()
    for v in [12670,12671,12672,12673]:
        q=t.system.extend(z^(1<<v)^(1<<7068))
        res=conditions(t,q,tt)
        print('try',v,res[0] if res[0]=='success'else res)
        if res[0]=='success':break
