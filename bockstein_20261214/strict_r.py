"""Ungauged comparison. Keep each ordinary secondary entry independent until after adding the signed rows."""
import sys
cli=sys.argv[:]
from theory_agent.raw_certificate import *
sys.argv=cli
import left_hidden as module
from inputs import HOME_ZIP
from zipfile import ZipFile
import hashlib
def obligations():
    module.U.clear();module.missing=600000
    out={}
    for key,pr in cert['proofs'].items():
        s,x,test=map(int,key.split('/'))
        src=200,s,x.bit_length()-1
        dst=200,s+1,test.bit_length()-1
        assert not any(c(q,src)for q in Q[200,s])
        assert not any(c(dst,p)for p in P[200,s+1])
        X={h(dst,src)}
        if x!=1:X.add(0)
        for q,z,i in pr:
            q,z=tuple(q),tuple(z)
            assert q in Q[q[:2]] and z in P[z[:2]]
            assert 0<=q[0]+1-z[0]<=width and z[1]==q[1]-2
            assert z[0]>=191
            X.symmetric_difference_update(mixed(q,z)[i])
        coeff=defaultdict(set)
        for w in X:
            assert w<HBASE
            a=w>>20;b=w&(envelope-1)
            if b in unknown:
                assert a<20000
                tag,var=unknown[b]
                assert tag=='u'
                coeff[a].add(var)
            else:
                assert b<20000
                assert not a or a<20000
                coeff[a or b].add(())
        out[key]=coeff
    return out

def coord(q):
    if not q:return ()
    ((m,t,j,*op),(n,s,i))=q
    assert s+2==t
    return m+1-n,n,s,i,j,op[0]if op else 0

def raw(A):
    return xor([ (coord(q),)for q in A])
def scan(maps):
    src='higher_comparison_workspace/secondary_extension/u_v8_28.json'
    with ZipFile(HOME_ZIP)as z:
        sha=dict((l[66:],l[:64])for l in z.read('SHA256SUMS').decode().splitlines())
        data=z.read(src)
    assert hashlib.sha256(data).hexdigest()==sha[src]
    print('initial',len(maps),sum(map(len,maps)),flush=True)
    take=set().union(*maps)
    rows={}
    end=len(data)
    while end:
        i=data.rfind(b'\n',0,end)
        line=data[i+1:end].strip().rstrip(b',')
        if len(line)>4:
            last=line.rfind(b'[[')
            assert last>=0
            v=coord(json.loads(line[last:-1]))
            if v in take:
                A=json.loads(line);r=raw(A)
                assert v in r
                rows[v]=A
                take.update(r)
        end=max(0,i)
    print('kept',len(rows),'free',len(take)-len(rows),flush=True)
    return rows

def reduce(maps,rows):
    @cache
    def norm(v):
        if v not in rows:return frozenset((v,))
        return frozenset(xor(norm(u)for u in raw(rows[v])if u!=v))
    return [xor(norm(v)for v in m)for m in maps]

if __name__=='__main__':
    a=obligations()
    maps=[row for c0 in a.values()for row in c0.values()]
    file=CERT/'raw_R_reduction.json.gz'
    if any(x in sys.argv for x in ('build','--build')) or not file.exists():
        rs=scan(maps)
        file.write_bytes(gzip.compress(json.dumps(list(rs.values()),separators=(',',':')).encode(),mtime=0))
    rows={coord(r[-1]):r for r in json.loads(gzip.decompress(file.read_bytes()))}
    r=reduce(maps,rows);bad=[v for v in r if v]
    print(len(rows),len(maps),len(bad),sum(map(len,bad)),[sorted(v)[:3]for v in bad[:2]])
    assert not bad
