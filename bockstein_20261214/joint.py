"""Combine all necessary ordinary relations discovered in the three strips."""
import pickle
import gzip,json
from leftchart import *
from common import build
from leftjoin import left_equations
from leftops import Left
from d3flags import chart_value
def extras():
    data=pickle.loads((BASE/'mixed_agent/bridges.pkl').read_bytes())
    for tag,v in data.items(): yield v,('mixed',tag)
    for e in [(3768,6176),(6177,),(6178,),(6179,),(3771,6180),(6181,)]:
        yield sum(1<<x for x in e),('ord',e)
def combine(verbose=True):
    m,q=constrained(CERT/'region.json.gz')
    t=build(m,left=194)
    for v,tag in extras():t.add(v,tag)
    if verbose:print('mixed+common',len(t.extra),flush=True)
    l=Left(m,BASE/'left/eta21.txt')
    for v,tag in left_equations(t,l):t.add(v,tag)
    for f in [(1,1),(3,2),(8,3)]:
        a=Operation(*f)
        for v,tag in a.rows(t.chart):t.add(v,tag)
        if verbose:print('with',f,len(t.extra),flush=True)
    return t
if __name__=='__main__':
    t=combine()
    t.report()
    print('locks',lock(t))
    z=t.system.extend(t.point)
    print('different',list(bits((z^t.point)&((1<<6383)-1)))[:24])
