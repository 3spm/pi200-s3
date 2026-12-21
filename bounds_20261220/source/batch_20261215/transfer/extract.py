"""Optional re-extraction of the raw cycle witnesses from the original archive."""
from pathlib import Path
from zipfile import ZipFile
import sys,json,hashlib
here=Path(__file__).resolve().parent
base=here.parents[1]
old=base/'bockstein_20261214'
O='work/sub60/operations/u_low27_hidden28.json'
P='numerical_upper_workspace/delta/'
S=P+'csigma20/u_csigma20.json'
def goals(tag):
    if tag==O:
        for j in range(2):yield {(0,169,18,3,j)}
        for j in range(4):yield {(1,169,18,3,j),(0,170,18,0,j)}
    else:
        for j in range(3):yield {(0,179,18,5,j)}
def sym(t):
    if t is None:return ()
    (m,h,j),(n,s,i)=t
    assert h==s+2
    return m+1-n,n,s,i,j
def readrow(x):
    ans=set()
    for item in x:ans.symmetric_difference_update([sym(item)])
    return ans
def extract(raw,tag):
    lines=raw.splitlines()
    piv={}
    for i,line in enumerate(lines[1:-1],1):
        a=readrow(json.loads(line.rstrip(b',')))
        parents=[]
        while a:
            p=max(a);assert p
            a.remove(p)
            if p not in piv:
                piv[p]=a,i,parents
                break
            a.symmetric_difference_update(piv[p][0])
            parents.append(piv[p][1])
    ps={i:set(t) for a,i,t in piv.values()}
    proofs=[]
    for g in goals(tag):
        pending=set()
        a=g.copy()
        while a:
            p=max(a)
            if p not in piv:raise ValueError((tag,g,a))
            b,i,pars=piv[p]
            a.remove(p);a.symmetric_difference_update(b)
            pending.symmetric_difference_update([i])
        r=[]
        while pending:
            i=max(pending)
            pending.remove(i)
            pending.symmetric_difference_update(ps[i])
            r.append(i)
        proofs.append(sorted(r))
    rowids=sorted(set().union(*proofs))
    print(tag,len(rowids),[len(q)for q in proofs],flush=True)
    return dict(sha256=hashlib.sha256(raw).hexdigest(),proofs=proofs,
                rows={str(i):json.loads(lines[i].rstrip(b','))for i in rowids})
def make(z):
    dat={k:extract(z.read(k),k)for k in (S,O)}
    (here/'cycles.json').write_text(json.dumps(dat,separators=(',',':'))+'\n')
    with ZipFile(here/'cells.zip','w',compression=8)as w:
        for f in [P+'ceta18/u_merged.res',P+'csigma20/u_csigma.ids',P+'csigma20/u_csigma20.json']:
            w.writestr(f,z.read(f))
if __name__=='__main__':
    with ZipFile(sys.argv[1] if len(sys.argv)>1 else Path.home()/'Downloads/Pi200-work-log.zip')as z:make(z)
