from jumpcones import *
from jeta import primary
import inspect
exec(inspect.getsource(c.Third).replace('range(13,high','range(12,high').replace('y=extremes(self.m[k,n+1,s-2],True)','y=extremes(self.m[k,n+1,s-2],True) if s>=13 else ([],units(self.P.dim2(k,n,s)))').replace('class Third','class Init12'),vars(c))
c.Third=c.Init12
exec(inspect.getsource(input_model).replace("'r_join'","'right_extension','r_join'"))
with contextlib.redirect_stdout(io.StringIO()):t=input_model()
for i in [1156,1155,1158,2075,2178,1161]:print(i,list(bits(t.tx.reduce(1<<i))))
P=t.P;vals=V(t)
def show(k,n,s):
    src=k,n,s;dst=k,n-1,s+3
    z,Z=t.spaces(*src)[0]
    cr=lambda k,v:apply(P.raw(*k)[0],v)
    print(src,'err',len(Z)-len(z),'B',compose(P.raw(*dst)[0],t.target(*dst).boundaries))
    for x,col in zip(z,columns(t,vals,src)):
        if col:print(cr(src,x),str({a:cr(dst,w)for a,w in col.items()})[:138])
if __name__=='__main__':
 for k,n,s in [(1,186,12),(1,201,13),(1,187,12)]:show(k,n,s)
