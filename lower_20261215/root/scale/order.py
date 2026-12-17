"""Finite input for the order test and removal of the top filtration-7 term."""
import contextlib, io, json, runpy
from pathlib import Path
if not __debug__:
    raise RuntimeError('Run with assertions enabled.')
here = Path(__file__).resolve().parent
# Reuse the core test against the same rebuilt U, q and Moore rows.
with contextlib.redirect_stdout(io.StringIO()):
    core = runpy.run_path(str(here.parent / 'core' / 'check.py'))
row, op, cmp, ss, one = [core[k] for k in ('row','op','cmp','ss','one')]
rows = {26:[6,9], 27:[5,8,10,11], 28:[5,6,7,10,11,12,13],
        29:[6,7,9,11,12,13,14], 31:[6,7,10,14,15], 32:[8,9,16],
        34:[6,7,8,10,13], 41:[7,9,12,15], 42:[7,8,9,11,14,17],
        55:[13,14,16,19,22,26,27]}
for n, ff in rows.items():
    assert row(n) == dict.fromkeys(ff, 1), (n,row(n))
assert not row(35,0,4) and not row(42,0,5)
assert row(62,0,7)=={7:1} and not row(63,0,6)
assert row(61,0,8)=={7:1,8:1}
assert row(69,0,8)=={8:1}
q = {(26,9):[1], (27,5):[3], (27,8):[1], (27,11):[1],
     (28,5):[1], (28,7):[1], (41,9):[1]}
for point, col in q.items():
    assert cmp(*point)==col,(point,cmp(*point))
products = {(27,5,8):[1], (34,6,8):[1], (28,5,4):[1], (31,6,32):[1],
            (62,7,8):[1], (61,8,8):[1]}
for a, v in products.items():
    assert op(*a)==v, (a, op(*a))
live = [(22,8,68), (23,7,69), (23,10,77), (24,4,65)]
for k,f,i in live:
    one(k,f,i,9000)
assert ss(23,4)==[(60,'1',None,9000),(61,'0',None,9000)]
for k,f in [(22,8),(23,4),(23,7),(23,10),(24,4)]:
    assert not any(d is None and l>9000 for h in range(f-1)
                   for _,_,d,l in ss(k+1,h))
arrows = [(24,6,70,3,73), (37,8,160,4,180)]
for k,f,i,r,j in arrows:
    one(k,f,i,10000-r)
    one(k-1,f+r,j,r)
    assert not any(d is None and l>9000 for a in range(f+r-1)
                   for _,_,d,l in ss(k,a))
assert 61<=2*34-2
assert all(m+k-4<=2*(m-4)-2 for m,k in [(56,6),(42,20)])
assert 63==2*32-1
assert core['inject'](61)==20
assert min(rows[55][-2:])+2>=20
report = {
    'U_by_absolute_degree':rows,
    'Moore_comparison':{f'{n},{f}':col for (n,f),col in q.items()},
    'primary_Sq':{f'{n},{f},Sq{k}':col for (n,f,k),col in products.items()},
    'permanent_Moore_rows':[60,61]+[i for _,_,i in live],
    'Moore_arrows_stem_AF_row_length_target':arrows,
    'F55_after_core':26, 'nu_square_image_in_F61':28,
    'K1_injective_from_F61':20, 'X41_generator':'X27(5) sigma^2',
    'filtration_7_X62':'adjoint of extension of X28(5) nu, evaluated on theta4 coextension',
    'fourfold_desuspensions_domain_codomain':[[58,52],[58,38]]
}
print(json.dumps(report,indent=2))
