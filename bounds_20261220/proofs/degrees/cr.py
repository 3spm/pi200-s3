import sys
from pathlib import Path
def crop(src,dest,w,s1=5,s2=15,L=102,H=183):
 rows=Path(src).read_text().splitlines()[1:]
 A=[];I={};N={}
 for e,l in enumerate(rows):
    n,s,j,c,*a=map(int,l.split())
    if L<=n<=H and s1<=s<=s2:
        b=[t for k,v in zip(a[::2],a[1::2]) if k in I and n+1-N[k]<=w for t in [I[k],v]]
        I[e]=len(A);N[e]=n
        A.append([n,s,j,len(b)//2,*b])
 with open(dest,'w') as out:
    print(s1,s2,L,H,len(A),file=out)
    for r in A:print(*r,file=out)
if __name__=='__main__':crop(sys.argv[1],sys.argv[2],*map(int,sys.argv[3:]))
