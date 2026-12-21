import hashlib,os,sys,struct,json,io,gzip
from pathlib import Path
from functools import cache
@cache
def count(d,b):
 if d<0:return 0
 if not d:return 1
 return sum(count(d-j,j//2)for j in range((d+1)//2,min(b,d)+1))
def crop(folder,low=170,high=204):
 files={};dims=[];rows=[]
 for f in range(10,23):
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
        if f==10:continue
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

def main():
 if not __debug__: raise ValueError("run with assertions enabled")
 path=Path(__file__).with_name('window.gz')
 z=crop(Path(sys.argv[1]))
 if '--create' in sys.argv:
    assert not path.exists()
    path.write_bytes(gzip.compress(json.dumps(z,separators=(',',':')).encode(),mtime=0))
 assert z==json.loads(gzip.decompress(path.read_bytes()))
 print('PASS raw admissible words through 204, levels 10 to 22')
if __name__=='__main__':main()
