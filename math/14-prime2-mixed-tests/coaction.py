"""Steenrod module to Milnor masks, after the caller has loaded the project libraries."""
from functools import cache
from chartcalc import parity, xor
from right29 import words, Solver
from milnor import Algebra, bits

A=Algebra(16)
def coaction(degrees,edges):
    """Convert the squares on the indicated cells to Milnor dual masks."""
    @cache
    def sq(i,d):
        if d not in degrees or i+d not in degrees:return 0
        if i==0:return 1
        t=i&-i
        if i==t:return int((d,d+i)in edges)
        c=i-t
        return sq(c,d)*sq(t,d+c)^xor(sq(j,d)*sq(i-j,d+j)
           for j in range(1,t//2+1)if not ((t-2*j)&~(c-j-1)))
    def val(w,d):
        for k in reversed(w):
            if not sq(k,d):return 0
            d+=k
        return 1
    M={}
    for d in degrees:
        for e in degrees:
            if e<=d:continue
            k=e-d
            B=Solver()
            for w in words(k):assert B.add(A.sq(w),val(w,d))
            v=sum(B.lift(1<<i)<<i for i in range(len(A.base[k])))
            if v:M[d,e]=v
            for a in range(1,k):
                b=k-a
                assert val((a,b),d)==parity(A.sq((a,b)),v)
    return M
