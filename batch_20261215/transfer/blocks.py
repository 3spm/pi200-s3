from jumpcones import *
with contextlib.redirect_stdout(io.StringIO()):t=input_model()
P=t.P
import gzip,json
from collections import defaultdict
def load(file):
 data=json.loads(gzip.decompress(open(file,'rb').read()))
 w,l,s,r=data['window']
 C={(d,n,f,i,j):tuple(x)for d,n,f,i,j,a,x in data['data'] if not a and d in [0,1,2,4,8]}
 return C,w,l,s,r
def action(key,C,W=-1,F=0):
 k,n,s=key
 h=n+W;f=s+F
 D=defaultdict(list)
 for v in P.raw(k,n,s)[0]:
    y=defaultdict(int)
    def use(src,d,inp,shift):
       for i in bits(inp):
        for j in range(P.dim[src+d+W,f]):
            for a in C.get((d,src,s,i,j),()):y[a]^=1<<(shift+j)
    m=P.dim[n,s]
    use(n,0,v&((1<<m)-1),0)
    if k and v>>m:
        use(n-k,0,v>>m,P.dim[h,f])
        use(n-k,k,v>>m,0)
    for a in y:
        if a not in D:D[a]=[0]*len(P.raw(*key)[0])
    idx=P.raw(*key)[0].index(v)
    for a,r in y.items():D[a][idx]=P.project(k,h,f,r)
 D.setdefault(0,[0]*len(P.raw(*key)[0]))
 return D
def commute(file,W=-1,F=0):
 C,width,low,lo,hi=load(file)
 count=0;old=len(t.piv),len(t.new)
 for key in t.alloc:
    k,n,s=key;a=k,n+W,s+F
    if s+3>hi or s<lo or k>width or n-1-k<low or a not in t.alloc:continue
    M=action(key,C,W,F)
    N=action((k,n-1,s+3),C,W,F)
    U=t.source(*key);V0=t.source(*a)
    X=t.target(k,n-1,s+3);Y=t.target(k,n-1+W,s+3+F)
    inputs=U.reps+U.boundaries
    H=annihilator(V0.reps+V0.boundaries,P.dim2(*a))
    D=[M[z] for z in M if z]
    inputs=compose(inputs,kernel([sum(apply(q,v)<<(i*40)for i,q in enumerate(D))^(sum(dot(g,apply(M[0],v))<<i for i,g in enumerate(H))<<(40*len(D)))for v in inputs]))
    tests=annihilator(Y.boundaries+compose(N[0],X.boundaries)+[b for z in N if z for b in compose(N[z],X.reps+X.boundaries)],P.dim2(k,n-1+W,s+3+F))
    for x in inputs:
     y=V0.project(apply(M[0],x))
     for a0 in tests:
        v=sum(dot(a0,b)<<i for i,b in enumerate(compose(N[0],X.reps)))
        u=sum(dot(a0,b)<<i for i,b in enumerate(Y.reps))
        eq=t.eq(key,U.project(x),v)^t.eq(a,y,u)
        if eq:count+=1;t.add(eq,0,('R',k,n,s,x,a0))
 print('R',old,'now',len(t.piv),len(t.new),count)
def show0(s):
 key=1,201,s; dst=1,200,s+3
 src=t.spaces(*key)[0];assert rank(src[0])==rank(src[1])
 print('V',s,'H',P.Q(200,s+2,1),'B',compose(P.raw(*dst)[0],t.target(*dst).boundaries))
 for x,col in zip(compose(P.raw(*key)[0],src[0]),columns(t,vals,key)):
    if col: print(x,{b:apply(P.raw(*dst)[0],v)for b,v in col.items()})
if __name__=='__main__':
 commute('../../bockstein_20261214/left/r16.txt.c.gz')
 vals=V(t)
 for s in [14,16,17,18,19,20,21,23]:show0(s)
