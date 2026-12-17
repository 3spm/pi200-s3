from fifth import *
class Trace(Matrix):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.tags=[]
        self.T={}
    def equation(self,v,tag):
        m=1<<len(self.tags);self.tags.append(tag)
        while v>1:
            i=v.bit_length()-1
            if i not in self.a.pivots:
                self.a.pivots[i]=v
                self.T[i]=m
                return
            v^=self.a.pivots[i]
            m^=self.T[i]
        if v:
            for i in bits(m):print(self.tags[i])
            raise ValueError('conflict')
    def force(self,K,x,y):
        t=self.t;r=self.r
        k,n,s=K;h=t.dim(r,k,n-1,s+r)
        a=combination(self.v[K],t.raw(r,K,x),h)
        y1=t.raw(r,(k,n-1,s+r),y)
        for j,u in enumerate(a):
            self.equation(u^(y1>>j&1),('force',K,x,y,j))
    def edges(self,keys=TYPES):
        t=self.t;r=self.r
        for key in keys:
            a,b,i,j=TYPES[key]
            for (k,n,s),U in self.v.items():
                if k!=a or (b,n+i,s+j)not in self.v:continue
                V=self.v[b,n+i,s+j]
                F=t.primary(r,key,n,s)
                G=t.primary(r,key,n-1,s+r)
                h=t.dim(r,b,n+i-1,s+j+r)
                R=rows(G,h)
                for u1,(x,d) in enumerate(zip(F,U,strict=True)):
                    for v1,(u,v) in enumerate(zip(left_compose(R,d),combination(V,x,h),strict=True)):
                        self.equation(u^v,(key,n,s,t.lift(r,(k,n,s),1<<u1),t.lift(r,(b,n+i,s+j),x),R[v1],1<<v1));self.count[key]+=1
if __name__=='__main__':
    tt=Sequence()
    for end in (False,True):
        a=Trace(tt,endpoint=end)
        a.edges()
        print('endpoint',end)
        for ix in [2,64]:
            print('test',ix,[[list(bits(u)) for u in col]for col in a.columns(('U',200,27),ix)])
        for x,y in [(2,32),(64,80)]:
            try:a.force(('U',200,27),x,y)
            except ValueError:continue
