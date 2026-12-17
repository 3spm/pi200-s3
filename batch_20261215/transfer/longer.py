from jumps import *
def core():
 R=model()
 R['zero at 12 through 14']=0,{s:1 for s in v('i',12,13,14)}
 R['loss at 15']=0,{'i15':1,'I12':-1}
 R['protect through 16']=-3,{'i15':1,'i16':1,'a13':-1,'I12':-1,'I13':-1}
 R['protect through 17']=-3,{'i15':1,'i16':1,'i17':1,'a13':-1,'I12':-1,'I13':-1,'y17':-1}
 R['protect with v']=-3,{'i15':1,'i16':1,'v17':1,'a13':-1,'I12':-1,'I13':-1,**{k:-1 for k in ends(17)}}
 R['18 from 14']=3,{x(14,18):1,x(15,18):1,'i17':-1}
 R['17 from 15']=0,{x(15,17):1,'y17':-1}
 R['22 from 19']=0,{x(19,22):1}
 R['early Y']=0,{**{k:1 for k in v('y',17,19,20,21)},**{k:-1 for k in acc('z',12,18)}}
 R["partial 14"]=0,{"n14":1}
 R["partial 13"]=0,{"n13":1,"y17":-1,"I12":-1,"v15":1,"v16":1,"v17":1}
 return R

def targets():
    G=goals()
    G['b']={x(i,j):1 for i,j in edges}
    for d in range(3,20):
        for w in [1,2]:
            G[f'b+{w}D{d}']={x(i,j):1+w*int(j-i>=d) for i,j in edges}
    G['b-D7']={x(i,j):1 for i,j in edges if j-i<7}
    for name,a,b in [('a',1,0),('G',1,1),('L',1,2),('H',1,3),('3b-a',-1,3)]:
        G[name]={**{x(i,j):b for i,j in edges},**{k:a for k in acc('a')}}
    return G

def main():
    import csv
    R=core()
    G=targets()
    path=here/'longer.json'
    generate='--generate' in sys.argv
    C=solve(R,G) if generate else json.loads(path.read_text())
    U=verify(R,G,C)
    # The separate nondivisible class above 37.
    for k in ['a','G','L','H']: U[k]+=1
    U['3b-a']-=1
    def output(p,content):
        if generate:p.write_text(content)
        else:assert p.read_text()==content
    output(path,json.dumps(C,indent=1)+'\n')
    hdr='a,b,a+b,a+2b,a+3b'
    pairs=[(a,b,a+b,a+2*b,a+3*b)for b in range(U['b']+1)for a in range(3,U['a']+1)
           if a+b<=U['G'] and a+2*b<=U['L'] and a+3*b<=U['H'] and 3*b-a<=U['3b-a']]
    output(out/'Pi200-longer-allowed.csv',hdr+'\n'+''.join(','.join(map(str,row))+'\n'for row in pairs))
    tbl=['minimum_jump,total_rank_cap,exact_jump_rank_cap,b_plus_D_cap,b_plus_2D_cap']
    for d in range(3,26):
        row=[d,U[f'at least {d}'],U.get(f'exact {d}',0),U.get(f'b+1D{d}',''),U.get(f'b+2D{d}','')]
        tbl.append(','.join(map(str,row)))
    output(out/'Pi200-longer-bounds.csv','\n'.join(tbl)+'\n')
    print('b inequality',C['b']['den'],C['b']['numerator'])
    print(len(pairs),'pairs', {k:U[k] for k in ['a','b','G','L','H','3b-a','b+2D5','total distance','b-D7']})

if __name__=='__main__':main()
