#!/usr/bin/env python3
"""Join B and F affine d2 constraints using the three coefficient maps."""
from probe import *

class Joint:
    def __init__(self):self.piv={};self.count=0
    def reduce(self,row):
        row=set(row)
        while row and max(row)in self.piv:row^=self.piv[max(row)]
        return row
    def add(self,row):
        self.count+=1;row=self.reduce(row)
        if row=={()}:raise AssertionError('Inconsistent affine constraints')
        if row:self.piv[max(row)]=row
    def normal(self,row):
        todo=set(row);out=set()
        while todo:
            k=max(todo)
            if k in self.piv:todo^=self.piv[k]
            else:todo.remove(k);out.add(k)
        return out
    def load(self,tag,path):
        for eq in json.loads(Path(path).read_text()):
            row=set()
            for v in eq:
                if v is None:k=()
                else:
                    (m,t,j),(n,s,i)=v;assert(m,t)==(n-1,s+2);k=tag,n,s,i,j
                row^={k}
            self.add(row)
    def pair(self,tag,n,s,inp,test):
        return self.normal({(tag,n,s,i,j)for i in range(inp.bit_length())if inp>>i&1 for j in range(test.bit_length())if test>>j&1})
    def map_eq(self,src,dst,n,s,stemshift,fshift,A,B,outdim):
        # A: primary map on source; B: primary map on its d2 target.
        for i,a in enumerate(A):
            for j in range(outdim):
                row={(dst,n+stemshift,s+fshift,k,j)for k in range(a.bit_length())if a>>k&1}
                row^={(src,n,s,i,k)for k,v in enumerate(B)if v>>j&1}
                self.add(row)
    def value(self,tag,n,s,inp,cols):
        for j in range(max(cols,default=0).bit_length()):
            v=comb(cols,inp)>>j&1
            r={(tag,n,s,i,j)for i in range(inp.bit_length())if inp>>i&1}
            if v:r.add(())
            self.add(r)

def build(which='f13'):
    b=Primary(WORK/'stabletails/t21.res');f=FModel(b,HERE/'cg124.ids')
    J=Joint();J.load('b',HERE/'b21.json');J.load('f',HERE/(which+'.json'))
    print('independent input ranks',len(J.piv))
    count=0
    for n in range(183,201):
        for s in range(20,29):
            try:
                c,C,A,full,mini=f.raw(n,s);cc,CC,AA,ff,mm=f.raw(n-1,s+2)
            except AssertionError:continue
            # alpha_F has degree zero, filtration one.
            J.map_eq('f','b',n,s,0,1,A,AA,b.D[n-1,s+3])
            # The top pinch has degree minus six and filtration zero.
            P=[f.expand(n,s,1<<i)[2]for i in range(len(C))]
            PP=[f.expand(n-1,s+2,1<<i)[2]for i in range(len(CC))]
            J.map_eq('f','b',n,s,-6,0,P,PP,b.D[n-7,s+2])
            # Bottom inclusion.
            I=[mini(1<<i)for i in range(b.D[n,s])]
            II=[mm(1<<i)for i in range(b.D[n-1,s+2])]
            J.map_eq('b','f',n,s,0,0,I,II,len(CC));count+=1
    print('naturality cells',count,'rank',len(J.piv))
    return b,f,J

def main():
    for which in ['f13','f14_safe']:
        print('SYSTEM',which)
        b,f,J=build(which)
        for x in [1,2,4,8,16,32,64,80,96,97]:
            print('F19725',x,[fmt(J.pair('f',197,25,x,1<<j))for j in range(len(f.C[196,27]))])
        for x in [64,128]:
            print('F19724',x,[fmt(J.pair('f',197,24,x,1<<j))for j in range(len(f.C[196,26]))])

if __name__=='__main__':main()
