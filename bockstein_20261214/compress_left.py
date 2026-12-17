"""Eliminate nuisance parameters in the positive-degree primary comparison.
Keep the first independent projected entries themselves as free coordinates."""
from inputs import BASE
from binary import bits
from pathlib import Path
import sys, json, gzip, time
def compress(inp,width=8,lo=180,slo=10,shi=27):
    dest=inp.with_suffix('.c.gz')
    raw={0:0}; bydegree=[[]for d in range(width+1)]
    with inp.open() as fi:
        for line in fi:
            a,n,s,i,j,b,v=line.split(' ',6)
            d,m,f,i,j,b=map(int,(a,n,s,i,j,b))
            if d>width or m<lo-8 or f<slo or f>shi:continue
            bydegree[d].append(((d,m,f,i,j,b),v))
    # Expressions in original variables are assigned ascending pivot labels
    # by first appearance. New free names denote independent observed bits.
    piv={}
    out=[]
    for group in bydegree:
        for key,v in group:
            r=0
            for w in v.split():
                r|=1<<raw.setdefault(int(w),len(raw))
            a=0
            while r>1:
                k=r.bit_length()-1
                if k not in piv:
                    x=1<<(len(piv)+1)
                    piv[k]=r,a^x
                    r,a=0,x
                    break
                u,b=piv[k]
                r^=u;a^=b
            out.append([*key,list(bits(r^a))])
        group.clear()
    dest.write_bytes(gzip.compress(json.dumps(dict(window=[width,lo-8,slo,shi],free=len(piv),data=out),separators=(',',':')).encode(),mtime=0))
    print(dest.name,len(raw),len(piv),len(out),sum(len(row[-1]) for row in out),flush=True)
if __name__=='__main__':
    for tag in sys.argv[1:]:compress(BASE/'left'/(tag+'.txt.proj'))
