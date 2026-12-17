"""Four filtrations in which a double requires a new Moore boundary on d4 or later."""
from bshort import *
import common as c
from binary import intersection
def lift(t,k):
    h,n,s=k
    Q=t.Q(h,n-1,s+3)
    d=[]
    for col in t.matrix[k]:
        y={}
        for v,x in zip(Q.reps,col,strict=True):
            for i in bits(t.system.reduce(x)):y[i]=y.get(i,0)^v
        d.append({i:v for i,v in y.items()if v})
    return d

def verify(t,s):
    sk='M',200,s-3
    tk='M',199,s
    z,p=t.P(*sk),t.Q(*sk)
    q=t.Q(*tk)
    a,b=t.P('U',200,s),t.Q('U',200,s)
    assert rank(p.reps+p.boundaries+z.reps+z.boundaries)==rank(z.reps+z.boundaries)
    d=lift(t,sk)
    J=m.j(200,s)
    H=b.reps+b.boundaries
    B=a.boundaries[:]
    def preimage(w):
        rel=kernel(compose(J,H)+w)
        return basis(compose(H,[x&((1<<len(H))-1)for x in rel]))
    # Enlarge W boundaries, enlarge possible ordinary cycles, shrink ordinary B.
    allcols=basis([v for x in d for v in x.values()])
    W=q.boundaries+allcols
    if s==22:
        assert rank(allcols)==2 and rank(allcols+[32,128])==2
        assert t.P('U',201,19).reps[0]==1 and lift(t,('U',201,19))[0]=={0:4}
        assert not t.Q('U',200,22).boundaries
        assert a.reps==[1,4,8]
        out=lift(t,('U',200,22))
        assert out[0].get(0)==1 and set(out[0].values())<={1,2} and out[1]=={}
        assert rank(preimage(W)+[1,4])==2 and rank(preimage(W))==2
        assert not any(v&1 for v in t.Q('U',199,25).boundaries)
        B.append(4)
        H=[4,8] # third cycles lie here
    if s==32:
        assert z.reps==[2,8] and d[1]=={} and d[0].get(0)==1
        assert set(d[0].values())=={1,16}
        assert all(v%2==0 for v in J+q.boundaries)
        W=q.boundaries # The one nonzero column is outside the pinched image.
        assert 2 in t.P('U',201,29).reps
        assert lift(t,('U',201,29))[t.P('U',201,29).reps.index(2)]=={0:5}
        assert rank(B)==rank(t.Q('U',200,32).boundaries)
        B.append(5)
    if s==34:
        assert allcols==[288] and rank(B+[1,12])==rank(B)==2
    if s==37:
        assert z.reps==[128] and 16 in t.P('U',201,34).reps
        assert apply(m.j(201,34),16)==128
        # By naturality any third image here is j of an ordinary boundary
        # modulo Q2. Subtract that boundary from the ordinary final cycle.
        W=q.boundaries
    A=preimage(W)
    assert rank(A+B)==rank(B)
    return dict(t=s,V_basis=z.reps,W_B2=q.boundaries,columns=d,pinch=J,
                final_preimage_after_restrictions=A,paid=B,third_increment_cap=0)

def run():
    # Common only uses the underlying affine family for P and Q. No chosen
    # point's cycles, boundaries, or third maps enter any rank estimate.
    t=c.Common(m.at(1))
    t.match()
    t.commute(('j','k','coextension','extension'))
    t.system.add(1^(1<<2354)) # transfer/PROOF.md
    out=[verify(t,s)for s in [22,32,34,37]]
    path=here/'bthird.json'
    data=json.dumps(out,indent=2)+'\n'
    if '--write'in sys.argv:path.write_text(data)
    assert data==path.read_text()
    print('PASS no double through Moore d3 in',[x['t']for x in out])
if __name__=='__main__':run()
