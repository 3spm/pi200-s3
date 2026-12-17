"""Extract checkable XOR combinations for the second incoming line in filtration 23."""
from collections import defaultdict
import sys,hashlib,json,zipfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
ZFILE=Path.home()/'Downloads/Pi200-work-log.zip'
O='work/sub60/operations/u_low27_hidden28.json'
E='numerical_upper_workspace/delta/ceta18/u_ceta18.json'
E0='numerical_upper_workspace/delta/ceta18/u_'
R=O,E
def sha(x):return hashlib.sha256(x).hexdigest()
def key(t):
    if not t:return ()
    (m,f,j),(n,s,i)=t
    assert f==s+2
    return m+1-n,n,s,i,j
def claims(tag):
    if tag==O:
        for i in [0,1,2,3,5]:
            for j in range(4):yield (0,201,20,i,j),0
            for j in range(5):yield (1,201,20,i,j),int(i in [0,2] and j in [3,4])
        for i in range(2):
            for j in range(5):yield (0,201,21,i,j),0
        for j in range(5):yield (0,202,20,0,j),int(j in [1,3])
    else:
        for i in range(9):yield (0,203,22,i,3),int(i in [4,5,7])
def build(raw,path):
    pivots={}
    lines=raw.splitlines()
    for i,b in enumerate(lines[1:-1],1):
        eq=json.loads(b.rstrip(b','))
        row=set()
        for t in eq:row.symmetric_difference_update([key(t)])
        parents=[]
        while row:
            v=max(row);assert v
            row.remove(v)
            if v not in pivots:
                pivots[v]=tuple(row),i,parents
                break
            parents.append(v)
            row.symmetric_difference_update(pivots[v][0])
    used=set();parts=[]
    for u,truth in claims(path):
        a={u};proof=set()
        while a and max(a):
            v=max(a);a.remove(v)
            if v not in pivots:raise ValueError(('missing',v,u))
            a.symmetric_difference_update(pivots[v][0])
            proof.symmetric_difference_update([v])
        assert int(bool(a))==truth,(u,truth,a)
        todo={pivots[v][1]:v for v in proof}
        refs=[]
        while todo:
            i=max(todo)
            v=todo.pop(i)
            refs.append(i)
            for t in pivots[v][2]:
                j=pivots[t][1]
                if j in todo:del todo[j]
                else:todo[j]=t
        parts.append([u,truth,sorted(refs)])
        used.update(refs)
    print(path,len(lines)-2,len(parts),len(used),max(len(x[2])for x in parts))
    return dict(sha256=sha(raw),proofs=parts,lines={str(i):json.loads(lines[i].rstrip(b','))for i in sorted(used)})
def make(z):
    out={p:build(z.read(p),p)for p in R}
    (HERE/'second23_xor.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
if __name__=='__main__':
    with zipfile.ZipFile(ZFILE)as z:make(z)
