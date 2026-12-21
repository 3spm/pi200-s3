"""Compare the exact compressed window with the original wide/dg22..29 inputs."""
"""Extract the 162..201 window of the original dg22..dg29 files."""
import hashlib,os,sys,struct,json,io,gzip
from pathlib import Path
from functools import cache
@cache
def count(d,b):
 if d<0:return 0
 if not d:return 1
 return sum(count(d-j,j//2)for j in range((d+1)//2,min(b,d)+1))
def crop(folder,low=162,high=201):
 files={};dims=[];rows=[]
 for f in range(22,30):
    name=f'dg{f}.bin';a=(folder/name).read_bytes()
    files[name]=hashlib.sha256(a).hexdigest()
    b=io.BytesIO(a)
    G=[];i=-1;pr=-1
    while h:=b.read(16):
        s,t,j,N=struct.unpack('<IIII',h)
        assert s==f and j==len(G)
        n=t-s
        assert n>=pr
        if n>high:break
        i=i+1 if n==pr else 0
        G.append((n,i));pr=n
        v=int.from_bytes(b.read(N*8),'little')
        if n<low:continue
        if not i:dims.append([f,n,0])
        dims[-1][2]+=1
        if f==22:continue
        off=0
        for m,q in old:
            if m>n+1:break
            d=n+1-m;cnt=count(d,t//2)
            if m>=low:
                assert 2*d<=t
                x=(v>>off)&((1<<cnt)-1)
                if x:rows.append([f,n,i,m,q,hex(x)])
            off+=cnt
        assert not v>>off
    old=G
 return dict(low=low,high=high,files=files,dims=dims,rows=rows)
if __name__=='__main__':
 if len(sys.argv)!=2 or not __debug__:raise RuntimeError("Run without -O, giving the original work/wide directory as the only argument.")
 expected=json.loads(gzip.decompress(Path(__file__).with_name("windows29.gz").read_bytes()))
 assert crop(Path(sys.argv[1]))==expected
 print('PASS all source hashes and coefficients from the original dg22 through dg29')
