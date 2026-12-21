"""Evaluate (14) for externally justified invariant factors of the projected group.
This script does not compute or certify stage groups. It never modifies the pair ledger.
"""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import csv

def invariants(exponents):
    if not all(type(e) is int and e>0 for e in exponents):
        raise ValueError('Expected positive integers e for cyclic groups of order 2**e.')
    q1=len(exponents)
    q2=sum(e>=2 for e in exponents)
    bulk=sum(max(0,e-2) for e in exponents)
    return q1,q2,bulk

def compatible(row, exponents, low=0, high=None):
    a,b,g,L,*_ = row
    q1,q2,bulk=invariants(exponents)
    d0=q1-(g-1)
    d1=q2-b
    cost=bulk+d0+d1
    if L!=a+2*b or g!=a+b or sum(exponents)+1-L!=cost:
        raise ValueError('The input pair row is inconsistent.')
    return min(d0,d1)>=0 and cost>=low and (high is None or cost<=high)

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--n',type=int,required=True,help='First omitted layer, at least 39')
    parser.add_argument('--exponents',type=int,nargs='*',required=True,
                        help='Torsion exponents of im(pi200 P_<n -> pi200 P_<38), with repetitions')
    parser.add_argument('--min-loss',type=int,default=0)
    parser.add_argument('--max-loss',type=int)
    opts=parser.parse_args()
    if opts.n<39 or opts.min_loss<0 or (opts.max_loss is not None and opts.max_loss<opts.min_loss):
        parser.error('Use n >= 39 and consistent nonnegative bounds on the loss.')
    q1,q2,z=invariants(opts.exponents)
    path=Path(__file__).resolve().parents[2]/'outputs/Pi200-allowed.csv'
    rows=[tuple(map(int,r)) for r in list(csv.reader(path.open()))[1:]]
    remaining=[r[:2] for r in rows if compatible(r,opts.exponents,opts.min_loss,opts.max_loss)]
    print('Conditional only. Input groups and tail bounds must be established separately.')
    print('q1, q2, z =',q1,q2,z)
    print('Surviving rows',len(remaining),'of',len(rows))
    print('Counts by b',dict(sorted(Counter(b for a,b in remaining).items())))
    if len(remaining)<=30:
        print('Pairs',remaining)
    if not remaining:
        print('The proposed inputs conflict with the ledger or its assumed comparison.')
if __name__=='__main__':
    main()
