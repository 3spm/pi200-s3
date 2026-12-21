"""Recheck the two primary entries needed for the Moore d3 restriction."""
from pathlib import Path
import hashlib,sys
if not __debug__:
    raise RuntimeError("Enable assertions")
r = Path(sys.argv[1])/'bockstein_20261214'/'left'/'full21.res'
assert hashlib.sha256(r.read_bytes()).hexdigest()=='c7ce21502af83485a1acb22c830100cb482dc87b7024e66a0f31c0c75bfd33e5'
rows=[]
first=[]
last=[]
with r.open() as f:
    next(f)
    for line in f:
        n,s,i,count,*a=map(int,line.split())
        if (n,s)==(192,13):
            first.append([(rows[g],v)for g,v in zip(a[::2],a[1::2],strict=True)if rows[g][0] in (190,191)])
        if (n,s,i)==(191,16,6):
            last.append([(rows[g],v)for g,v in zip(a[::2],a[1::2],strict=True)if rows[g][0] in (189,190)])
        rows.append((n,s,i))
assert first == [[] for _ in range(5)]
assert last == [[((190,15,1),1)]]
print("Primary eta coextension sends the whole source to zero and reads top 2 as output 64.")
