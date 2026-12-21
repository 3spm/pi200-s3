"""The Moore lift for the second test in filtration 16. See protect.md."""
from delta_check import BASE
from plane16check import setup, compose, fixed, chart, chart_value, contextlib, io

def protect(t):
    P = t.P
    op = 1,0,14,1,((1,0,1),)
    assert P.raw(1,187,11)[0] == [1,2,4,8]
    assert P.dim[187,11] == 2
    assert P.map(op,187,11)[2] == 2
    assert fixed(t.m[1,187,11])[2] == 0
    # Restriction kills the third differential even before any bottom quotient.
    row = chart['186,11']
    assert row['source_cycles'] == [1,2]
    assert row['target'] == [185,14] and not row['target_B2_upper']
    assert row['quotient_tests'] == [1,2,4,8,16]
    assert all(t.tx.reduce(chart_value(row,1,q)) == 0 for q in row['quotient_tests'])
    # The entire top-only second kernel at K(186),14 is already hit.
    assert P.raw(1,186,14)[0] == [1,2,4,8,16,32]
    assert P.dim[186,14] == 2
    assert compose(P.raw(1,185,16)[0],fixed(t.m[1,186,14][:2])) == [8,8]
    assert P.raw(1,187,12)[0][0] == 1
    assert compose(P.raw(1,186,14)[0],fixed(t.m[1,187,12][:1])) == [3]
    assert P.Q(185,15,16) == [0,0,12,4,0]
    assert not any(q & ~12 for q in P.map(op,186,15))
    print('PASS the lift of Z12[2] is a Moore third cycle. Its fourth image lies in span(4,8).')

if __name__ == '__main__':
    with contextlib.redirect_stdout(io.StringIO()):
        t=setup()
    protect(t)
