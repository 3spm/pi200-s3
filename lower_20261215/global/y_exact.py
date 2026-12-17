"""Compact replay for y_exact.md. Run python3 -B y_exact.py [Pi200-work-log.zip]."""
import json,zipfile,sys,hashlib
from pathlib import Path
assert __debug__
file=Path(sys.argv[1]).expanduser()if len(sys.argv)>1 else Path.home()/'Downloads/Pi200-work-log.zip'
with zipfile.ZipFile(file)as z:
 C=z.read('work/sub60/orientation/sources/C2.js')
assert hashlib.sha256(C).hexdigest()=='cce5ed28c96eb7d92c38afebc0273f6038bd7c62b8aaecd88dfee5711d889f42'
J=json.loads(C.decode().split('=',1)[1].strip().rstrip(';'))
B=J['bullets']
for n,f in [(61,16),(62,16),(70,17)]:
 assert 5*f>(n+1)-3+16
 u=v=f
 for r in range(2,5):u,v=max(u,v+r),max(v,u-r)
 assert (u,v)==(f+4,f)
 assert 5*(u-1)>n-4+25
 print('E5 pair',n,n+1,'injective from',u,'surjective from',v)
def row(n,f):
 return {i:b['l'] for i,b in enumerate(B)if(round(b['x']),round(b['y']))==(n,f)}
assert [row(66,f)for f in range(16,20)]==[{676:9997},{},{721:9996},{750:9997}]
for i,r,j in [(676,3,722),(721,4,794),(750,3,793)]:
 assert dict(i=i,r=r,j=[j]) in J['diffs'] and B[j]['l']==r
print('M66 f16..19 all disappear on or before page five.')
lines=[(round(b['y']),i,b['l'])for i,b in enumerate(B)if round(b['x'])==58 and round(b['y'])>=19]
assert all(l in [2,3,4,9998,9997,9996,9000]for f,i,l in lines)
survivors=[(f,i) for f,i,l in lines if l==9000]
assert survivors==[(28,765),(29,799),(30,824)]
print('M58 high survivors',survivors,'order',2**len(survivors))
