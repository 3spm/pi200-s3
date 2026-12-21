"""Prepare independently replayable inputs for the high rank test."""
from pathlib import Path
import sys,os,struct,hashlib,json,gzip,zipfile,sqlite3,re
from functools import cache
from collections import Counter
from regenerate29 import count
out=Path(__file__).resolve().parent
def window(root):
 low,high=153,201
 files={};dims=[];rows=[]
 for f in range(24,37):
    name=f'dg{f}.bin';a=(root/'primary'/name).read_bytes()
    files[name]=hashlib.sha256(a).hexdigest()
    import io
    b=io.BytesIO(a);G=[];i=-1;pr=-1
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
        if f==24:continue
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
 print('cropped',len(rows),flush=True)
 return dict(low=low,high=high,files=files,dims=dims,rows=rows)
def loweq(root):
 path=root/'compat_agent/low_u.json'
 seeking={(154,24,0),(154,24,2)}
 def which(k):
    if not k:return False
    (m,t,j,d),(n,s,i)=k
    return (n,s,i)in seeking and m==n-1 and not d
 found=[]
 with path.open()as fp:
    for i,line in enumerate(fp):
        if len(line)<3 or '[154,24,'not in line.replace(' ',''):continue
        v=json.loads(line.rstrip().rstrip(','))
        if which(v[-1]):found.append([i+1,v])
 print('low',[(i,len(r))for i,r in found],flush=True)
 return [hashlib.sha256(path.read_bytes()).hexdigest(),found]
def lin(path):
 with zipfile.ZipFile(path)as z:
    name,=[n for n in z.namelist()if re.fullmatch('kervaire/Ceta_AdamsSS_t[0-9]+.db',n)]
    b=z.read(name)
    db=sqlite3.connect(':memory:');db.deserialize(b)
    result=list(map(list,db.execute('select id,t-s,s,base,diff,level from Ceta_AdamsE2_ss where (t-s,s) in ((47,5),(46,8),(47,6),(48,3),(46,7)) order by id')))
    print('lin',result,flush=True);db.close()
    return [name,hashlib.sha256(b).hexdigest(),result]
if __name__=='__main__':
 if not __debug__ or len(sys.argv)!=2:raise RuntimeError("Supply the original bockstein_20261214 directory and enable assertions.")
 root=Path(sys.argv[1])
 data=window(root);data['lin']=lin(out.parent/'source/lower_20261215/inputs/kervaire_database.zip');data['loweq']=loweq(root)
 assert data==json.loads(gzip.decompress((out/'windows33.gz').read_bytes()))
 print('PASS original dg24..36, secondary equations and stable rows')
