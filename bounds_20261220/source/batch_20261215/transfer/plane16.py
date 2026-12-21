"""Integer rank and region certificates for plane16.md. No optimizer needed for replay."""
from rankcuts import *

def plus():
    R=program()
    pre=[x(i,j) for i,j in edges if j<=17]
    extra(R,'rank from 13',1,['delta'])
    extra(R,'incoming 16',0,['delta'],(-1,['i16']))
    extra(R,'split at 13 with third',-3,['delta'],(-1,['a13','I13']))
    extra(R,'third 16',1,ends(16)+['i16'],(-1,['I12','delta']))
    extra(R,'prefix 17',4,pre,['z12'],acc('i',15,17),(-1,['y17','I12','delta']))
    extra(R,'two tests 16',-2,(-1,['a16','I16','i15','i16']))
    extra(R,'two tests plus 15',-3,(-1,['a15','a16','I15','I16','i15','i16']))
    extra(R,'four tests',-4,(-1,acc('a',15,17)+acc('I',15,17)+['I12','delta']))
    extra(R,'three tests',-3,(-1,acc('a',15,16)+acc('I',15,16)+['I12','delta']))
    extra(R,'both',2,ends(15)+ends(16))
    extra(R,'no motion',1,ends(16),(-1,['i15']))
    extra(R,'prefix',4,pre,['z12'],(-1,['y17']))
    return R

def main():
    generate='--generate' in sys.argv
    R,G=plus(),objectives()
    path=here/'plane16.json'
    if generate:
        C=solve(R,G)
        verify(R,G,C)
        path.write_text(json.dumps(C,indent=1)+'\n')
    C=json.loads(path.read_text())
    U=verify(R,G,C)
    def emit(tag,content):
        f=out/('Pi200-plane16-'+tag+'.csv')
        if generate:f.write_text(content)
        assert f.read_text()==content,tag
    def formatted(rows):
        return ''.join(','.join(map(str,row))+'\n' for row in rows)
    # There is one split factor above the modeled grades.
    limits=[U['a']+1,U['b'],U['G']+1,U['L']+1,U['H']+1,U['3b-a']-1]
    assert limits==[61,25,61,64,87,68]
    with (out/'Pi200-longer-allowed.csv').open() as f:
        reader=csv.reader(f)
        header=next(reader)
        prev=[tuple(map(int,row)) for row in reader]
    def points(cut):
        return [(a,b,a+b,a+2*b,a+3*b) for b in range(26) for a in range(3,62)
                if a+b<=61 and a+2*b<=64 and a+3*b<=87 and 3*b-a<=cut]
    assert prev==points(70)
    keep=points(limits[-1])
    excluded=sorted(set(prev)-set(keep))
    assert [x[:2] for x in excluded]==[(3,24),(5,25),(6,25)]
    emit('allowed',formatted([header]+keep))
    emit('excluded',formatted([header]+excluded))
    # Rank caps, using D_(d+1) <= D_d as well.
    rows=[['minimum_jump','D','J','b_plus_D','b_plus_2D']]
    once,twice=2*U['b'],3*U['b']
    for d in range(3,20):
        capD=U[f'at least {d}']
        once=min(once,U['b']+capD,U[f'b+1D{d}'])
        twice=min(twice,once+capD,U[f'b+2D{d}'])
        rows.append([d,capD,U[f'exact {d}'],once,twice])
    emit('global',formatted(rows))
    # The following projections only apply with the given extra rank hypothesis.
    rows=[['rank_cap','b_max','a_plus_3b_max','3b_minus_a_max','pairs_remaining',
           'D3','D4','D5','D6','D7','D8']]
    for r in range(26):
        feasible=[(a,b) for a,b,*_ in keep
                  if all(u*(a-1)+w*b<=U[f'mixed {u},{w}']+r for u,w in weights)]
        B=max(b for a,b in feasible)
        row=[r,B,max(a+3*b for a,b in feasible),max(3*b-a for a,b in feasible),len(feasible)]
        row+=[min(B,U[f'at least {d}'],U[f'mix {d}']+r) for d in range(3,9)]
        rows.append(row)
    emit('conditional',formatted(rows))
    assert [U[k] for k in ('mix 0','mixed 0,3','mixed -1,3','mixed 1,3',
                            '3b on 7','no fifth 0')]==[15,64,59,75,68,24]
    print('PASS',len(C),'integer certificates and four tables')
    print('a,b,G,L,H,3b-a caps',limits,'pairs',len(prev),'->',len(keep))
    print('Excluded',[(a,b) for a,b,*_ in excluded])
    print('With rank budget E = 0..12, b caps',[r[1] for r in rows[1:14]])
if __name__=='__main__':main()
